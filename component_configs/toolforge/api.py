import atexit
import functools
import os
import socket
import ssl
from contextlib import ExitStack
from typing import Any
from urllib.parse import urlsplit

import httpx2
from fabric import Connection

from component_configs.settings import TOOLFORGE_API_SSH_TUNNEL, TOOLFORGE_API_URL, TOOLFORGE_SSH_HOST, USER_AGENT
from component_configs.toolforge.api_client import AuthenticatedClient
from component_configs.toolforge.api_client.types import Response


class ApiError(Exception):
    pass


def _format_details(status: str, headers: httpx2.Headers, body: bytes) -> str:
    formatted_headers = "\n".join(f"  {name}: {value}" for name, value in headers.items())
    return f"{status}\nHeaders:\n{formatted_headers}\nBody:\n{body.decode(errors='replace')}"


def describe_response(response: httpx2.Response) -> str:
    return _format_details(
        f"{response.request.method} {response.request.url} -> {response.status_code} {response.reason_phrase}",
        response.headers,
        response.content,
    )


def unwrap[T](response: Response[Any], expected: type[T]) -> T:
    if not 200 <= response.status_code < 300 or not isinstance(response.parsed, expected):
        raise ApiError(
            _format_details(
                f"Expected {expected.__name__}, got {type(response.parsed).__name__} "
                f"({response.status_code} {response.status_code.phrase})",
                response.headers,
                response.content,
            )
        )
    return response.parsed


def _raise_on_non_json_error(response: httpx2.Response) -> None:
    # The generated client assumes error bodies are JSON, which fails confusingly on e.g. nginx error pages
    if response.is_error and "json" not in response.headers.get("content-type", ""):
        response.read()
        raise ApiError(describe_response(response))


@functools.cache
def _open_tunnel() -> str:
    target = urlsplit(TOOLFORGE_API_URL)
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        local_port = sock.getsockname()[1]

    stack = ExitStack()
    stack.enter_context(
        Connection(TOOLFORGE_SSH_HOST).forward_local(
            local_port, remote_port=target.port or 443, remote_host=target.hostname, local_host="127.0.0.1"
        )
    )
    atexit.register(stack.close)
    return f"https://127.0.0.1:{local_port}"


def _load_cert_chain(context: ssl.SSLContext, cert: str, key: str) -> None:
    fds = []
    try:
        for data in (cert, key):
            read_fd, write_fd = os.pipe()
            fds.append(read_fd)
            os.write(write_fd, data.encode())
            os.close(write_fd)
        context.load_cert_chain(f"/dev/fd/{fds[0]}", f"/dev/fd/{fds[1]}")
    finally:
        for fd in fds:
            os.close(fd)


def create_client(cert: str, key: str) -> AuthenticatedClient:
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    _load_cert_chain(context, cert, key)

    base_url = _open_tunnel() if TOOLFORGE_API_SSH_TUNNEL else TOOLFORGE_API_URL
    client = AuthenticatedClient(base_url=base_url, token="", raise_on_unexpected_status=False)
    # Supply our own httpx client, as the generated one always sends an Authorization header,
    # which the API rejects when combined with a client certificate
    return client.set_httpx_client(
        httpx2.Client(
            base_url=base_url,
            headers={
                "Host": urlsplit(TOOLFORGE_API_URL).netloc,
                "User-Agent": USER_AGENT,
            },
            timeout=httpx2.Timeout(60),
            verify=context,
            transport=httpx2.HTTPTransport(verify=context, retries=5),
            event_hooks={"response": [_raise_on_non_json_error]},
        )
    )
