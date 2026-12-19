from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.job_created import JobCreated
from ...models.job_deleted import JobDeleted
from ...models.job_restarted import JobRestarted
from ...models.job_updated import JobUpdated
from ...types import Response


def _get_kwargs(
    tool_name: str,
    *,
    body: list[JobCreated | JobDeleted | JobRestarted | JobUpdated],
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/logs/v1/tool/{tool_name}/source/jobs/log".format(
            tool_name=quote(str(tool_name), safe=""),
        ),
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item: dict[str, Any]
        if (
            isinstance(body_item_data, JobUpdated)
            or isinstance(body_item_data, JobRestarted)
            or isinstance(body_item_data, JobDeleted)
        ):
            body_item = body_item_data.to_dict()
        else:
            body_item = body_item_data.to_dict()

        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    body: list[JobCreated | JobDeleted | JobRestarted | JobUpdated],
) -> Response[Any]:
    """Write Jobs Logs

    Args:
        tool_name (str):
        body (list[JobCreated | JobDeleted | JobRestarted | JobUpdated]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    tool_name: str,
    *,
    client: AuthenticatedClient,
    body: list[JobCreated | JobDeleted | JobRestarted | JobUpdated],
) -> Response[Any]:
    """Write Jobs Logs

    Args:
        tool_name (str):
        body (list[JobCreated | JobDeleted | JobRestarted | JobUpdated]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
