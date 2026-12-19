from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.logs_get_tool_logs_line_order_and_anchoring import LogsGetToolLogsLineOrderAndAnchoring
from ...models.sources import Sources
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tool_name: str,
    *,
    lines: int | Unset = 0,
    since: str | Unset = "1h",
    until: str | Unset = "0s",
    direction: LogsGetToolLogsLineOrderAndAnchoring | Unset = LogsGetToolLogsLineOrderAndAnchoring.OLDEST_FIRST,
    bucket_offset: int | Unset = 0,
    sources: list[Sources] | Unset = UNSET,
    job_names: list[str] | Unset = UNSET,
    build_ids: list[str] | Unset = UNSET,
    deployment_ids: list[str] | Unset = UNSET,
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

    json_sources: list[str] | Unset = UNSET
    if not isinstance(sources, Unset):
        json_sources = []
        for sources_item_data in sources:
            sources_item = sources_item_data.value
            json_sources.append(sources_item)

    params["sources"] = json_sources

    json_job_names: list[str] | Unset = UNSET
    if not isinstance(job_names, Unset):
        json_job_names = job_names

    params["job_names"] = json_job_names

    json_build_ids: list[str] | Unset = UNSET
    if not isinstance(build_ids, Unset):
        json_build_ids = build_ids

    params["build_ids"] = json_build_ids

    json_deployment_ids: list[str] | Unset = UNSET
    if not isinstance(deployment_ids, Unset):
        json_deployment_ids = deployment_ids

    params["deployment_ids"] = json_deployment_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/logs/v1/tool/{tool_name}/logs".format(
            tool_name=quote(str(tool_name), safe=""),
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
    *,
    client: AuthenticatedClient,
    lines: int | Unset = 0,
    since: str | Unset = "1h",
    until: str | Unset = "0s",
    direction: LogsGetToolLogsLineOrderAndAnchoring | Unset = LogsGetToolLogsLineOrderAndAnchoring.OLDEST_FIRST,
    bucket_offset: int | Unset = 0,
    sources: list[Sources] | Unset = UNSET,
    job_names: list[str] | Unset = UNSET,
    build_ids: list[str] | Unset = UNSET,
    deployment_ids: list[str] | Unset = UNSET,
) -> Response[Any]:
    """Get Tool Logs

     Retrieve Toolforge-wide logs (including system events) for a given tool.

    Args:
        tool_name (str):
        lines (int | Unset): Total number of log lines to retrieve. Skip or pass 0 to get all logs
            (no limit). A pagination token will be included in the response if fewer lines are
            returned and more are available. Update the lines parameter accordingly between paginated
            calls. Default: 0.
        since (str | Unset): Retrieve logs from this time Default: '1h'.
        until (str | Unset): Retrieve logs up to this time Default: '0s'.
        direction (LogsGetToolLogsLineOrderAndAnchoring | Unset): `oldest_first` returns `lines`
            log entries in chronological order, starting with `since`.
            `newest_first` returns `lines` log entries in **reverse** chronological order, starting
            with `until`.
            When `lines` is zero (or unspecified), all log entries in the since/until range are
            returned, still in the order specified by this parameter. Default:
            LogsGetToolLogsLineOrderAndAnchoring.OLDEST_FIRST.
        bucket_offset (int | Unset): Implementation detail, only meaningful when copied from a
            pagination response field. Semantics will change without notice! Default: 0.
        sources (list[Sources] | Unset): Comma-separated list of sources to only retrieve logs
            for.
        job_names (list[str] | Unset): Comma-separated list of jobs to select logs for.
        build_ids (list[str] | Unset): Comma-separated list of build IDs to select logs for.
        deployment_ids (list[str] | Unset): Comma-separated list of deployment IDs to select logs
            for.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        lines=lines,
        since=since,
        until=until,
        direction=direction,
        bucket_offset=bucket_offset,
        sources=sources,
        job_names=job_names,
        build_ids=build_ids,
        deployment_ids=deployment_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    tool_name: str,
    *,
    client: AuthenticatedClient,
    lines: int | Unset = 0,
    since: str | Unset = "1h",
    until: str | Unset = "0s",
    direction: LogsGetToolLogsLineOrderAndAnchoring | Unset = LogsGetToolLogsLineOrderAndAnchoring.OLDEST_FIRST,
    bucket_offset: int | Unset = 0,
    sources: list[Sources] | Unset = UNSET,
    job_names: list[str] | Unset = UNSET,
    build_ids: list[str] | Unset = UNSET,
    deployment_ids: list[str] | Unset = UNSET,
) -> Response[Any]:
    """Get Tool Logs

     Retrieve Toolforge-wide logs (including system events) for a given tool.

    Args:
        tool_name (str):
        lines (int | Unset): Total number of log lines to retrieve. Skip or pass 0 to get all logs
            (no limit). A pagination token will be included in the response if fewer lines are
            returned and more are available. Update the lines parameter accordingly between paginated
            calls. Default: 0.
        since (str | Unset): Retrieve logs from this time Default: '1h'.
        until (str | Unset): Retrieve logs up to this time Default: '0s'.
        direction (LogsGetToolLogsLineOrderAndAnchoring | Unset): `oldest_first` returns `lines`
            log entries in chronological order, starting with `since`.
            `newest_first` returns `lines` log entries in **reverse** chronological order, starting
            with `until`.
            When `lines` is zero (or unspecified), all log entries in the since/until range are
            returned, still in the order specified by this parameter. Default:
            LogsGetToolLogsLineOrderAndAnchoring.OLDEST_FIRST.
        bucket_offset (int | Unset): Implementation detail, only meaningful when copied from a
            pagination response field. Semantics will change without notice! Default: 0.
        sources (list[Sources] | Unset): Comma-separated list of sources to only retrieve logs
            for.
        job_names (list[str] | Unset): Comma-separated list of jobs to select logs for.
        build_ids (list[str] | Unset): Comma-separated list of build IDs to select logs for.
        deployment_ids (list[str] | Unset): Comma-separated list of deployment IDs to select logs
            for.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        lines=lines,
        since=since,
        until=until,
        direction=direction,
        bucket_offset=bucket_offset,
        sources=sources,
        job_names=job_names,
        build_ids=build_ids,
        deployment_ids=deployment_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
