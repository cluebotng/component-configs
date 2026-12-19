from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.logs_get_job_logs_line_order_and_anchoring import LogsGetJobLogsLineOrderAndAnchoring
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tool_name: str,
    job_name: str,
    *,
    lines: int | Unset = 0,
    since: str | Unset = "1h",
    until: str | Unset = "0s",
    direction: LogsGetJobLogsLineOrderAndAnchoring | Unset = LogsGetJobLogsLineOrderAndAnchoring.OLDEST_FIRST,
    bucket_offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["lines"] = lines

    params["since"] = since

    params["until"] = until

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction.value

    params["direction"] = json_direction

    params["bucket_offset"] = bucket_offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/logs/v1/tool/{tool_name}/job/{job_name}/logs".format(
            tool_name=quote(str(tool_name), safe=""),
            job_name=quote(str(job_name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | None:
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
    until: str | Unset = "0s",
    direction: LogsGetJobLogsLineOrderAndAnchoring | Unset = LogsGetJobLogsLineOrderAndAnchoring.OLDEST_FIRST,
    bucket_offset: int | Unset = 0,
) -> Response[Any]:
    """Get Job Logs

     Retrieve the logs for a specific tool.

    Args:
        tool_name (str):
        job_name (str):
        lines (int | Unset): Total number of log lines to retrieve. Skip or pass 0 to get all logs
            (no limit). A pagination token will be included in the response if fewer lines are
            returned and more are available. Update the lines parameter accordingly between paginated
            calls. Default: 0.
        since (str | Unset): Retrieve logs from this time Default: '1h'.
        until (str | Unset): Retrieve logs up to this time Default: '0s'.
        direction (LogsGetJobLogsLineOrderAndAnchoring | Unset): `oldest_first` returns `lines`
            log entries in chronological order, starting with `since`.
            `newest_first` returns `lines` log entries in **reverse** chronological order, starting
            with `until`.
            When `lines` is zero (or unspecified), all log entries in the since/until range are
            returned, still in the order specified by this parameter. Default:
            LogsGetJobLogsLineOrderAndAnchoring.OLDEST_FIRST.
        bucket_offset (int | Unset): Implementation detail, only meaningful when copied from a
            pagination response field. Semantics will change without notice! Default: 0.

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
        until=until,
        direction=direction,
        bucket_offset=bucket_offset,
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
    until: str | Unset = "0s",
    direction: LogsGetJobLogsLineOrderAndAnchoring | Unset = LogsGetJobLogsLineOrderAndAnchoring.OLDEST_FIRST,
    bucket_offset: int | Unset = 0,
) -> Response[Any]:
    """Get Job Logs

     Retrieve the logs for a specific tool.

    Args:
        tool_name (str):
        job_name (str):
        lines (int | Unset): Total number of log lines to retrieve. Skip or pass 0 to get all logs
            (no limit). A pagination token will be included in the response if fewer lines are
            returned and more are available. Update the lines parameter accordingly between paginated
            calls. Default: 0.
        since (str | Unset): Retrieve logs from this time Default: '1h'.
        until (str | Unset): Retrieve logs up to this time Default: '0s'.
        direction (LogsGetJobLogsLineOrderAndAnchoring | Unset): `oldest_first` returns `lines`
            log entries in chronological order, starting with `since`.
            `newest_first` returns `lines` log entries in **reverse** chronological order, starting
            with `until`.
            When `lines` is zero (or unspecified), all log entries in the since/until range are
            returned, still in the order specified by this parameter. Default:
            LogsGetJobLogsLineOrderAndAnchoring.OLDEST_FIRST.
        bucket_offset (int | Unset): Implementation detail, only meaningful when copied from a
            pagination response field. Semantics will change without notice! Default: 0.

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
        until=until,
        direction=direction,
        bucket_offset=bucket_offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
