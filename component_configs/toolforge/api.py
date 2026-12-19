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


def unwrap[T](response: Response[Any], expected: type[T]) -> T:
    if not 200 <= response.status_code < 300 or not isinstance(response.parsed, expected):
        raise ApiError(f"{response.status_code}: {response.content.decode(errors='replace')}")
    return response.parsed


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

    return AuthenticatedClient(
        base_url=_open_tunnel() if TOOLFORGE_API_SSH_TUNNEL else TOOLFORGE_API_URL,
        token="",
        prefix="",
        headers={
            "Host": urlsplit(TOOLFORGE_API_URL).netloc,
            "User-Agent": USER_AGENT,
        },
        timeout=httpx2.Timeout(60),
        verify_ssl=context,
        httpx_args={"transport": httpx2.HTTPTransport(verify=context, retries=5)},
        raise_on_unexpected_status=False,
    )
