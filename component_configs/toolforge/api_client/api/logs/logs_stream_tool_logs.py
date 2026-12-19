from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tool_name: str,
    job_name: str,
    *,
    lines: int | Unset = 0,
    since: str | Unset = "1h",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["lines"] = lines

    params["since"] = since

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/logs/v1/tool/{tool_name}/job/{job_name}/logs_stream".format(
            tool_name=quote(str(tool_name), safe=""),
            job_name=quote(str(job_name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | None:
    if response.status_code == 200:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tool_name: str,
    job_name: str,
    *,
    client: AuthenticatedClient,
    lines: int | Unset = 0,
    since: str | Unset = "1h",
) -> Response[Any]:
    """Stream Tool Logs

     Stream logs from a job.

    Args:
        tool_name (str):
        job_name (str):
        lines (int | Unset): Total number of lines of logs to retrieve, note that there's a
            maximum limit, skip or pass 0 to use the default 500. Default: 0.
        since (str | Unset): Retrieve logs from this time Default: '1h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        job_name=job_name,
        lines=lines,
        since=since,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    tool_name: str,
    job_name: str,
    *,
    client: AuthenticatedClient,
    lines: int | Unset = 0,
    since: str | Unset = "1h",
) -> Response[Any]:
    """Stream Tool Logs

     Stream logs from a job.

    Args:
        tool_name (str):
        job_name (str):
        lines (int | Unset): Total number of lines of logs to retrieve, note that there's a
            maximum limit, skip or pass 0 to use the default 500. Default: 0.
        since (str | Unset): Retrieve logs from this time Default: '1h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        job_name=job_name,
        lines=lines,
        since=since,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
