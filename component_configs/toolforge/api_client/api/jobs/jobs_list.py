from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.jobs_job_list_response import JobsJobListResponse
from ...models.jobs_response_messages import JobsResponseMessages
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tool_name: str,
    *,
    include_unset: bool | Unset = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_unset"] = include_unset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/jobs/v1/tool/{tool_name}/jobs".format(
            tool_name=quote(str(tool_name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> JobsJobListResponse | JobsResponseMessages | None:
    if response.status_code == 200:
        response_200 = JobsJobListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = JobsResponseMessages.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[JobsJobListResponse | JobsResponseMessages]:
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
    include_unset: bool | Unset = True,
) -> Response[JobsJobListResponse | JobsResponseMessages]:
    """Returns the list of jobs defined for this Toolforge tool account.

    Args:
        tool_name (str):
        include_unset (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JobsJobListResponse | JobsResponseMessages]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        include_unset=include_unset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tool_name: str,
    *,
    client: AuthenticatedClient,
    include_unset: bool | Unset = True,
) -> JobsJobListResponse | JobsResponseMessages | None:
    """Returns the list of jobs defined for this Toolforge tool account.

    Args:
        tool_name (str):
        include_unset (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JobsJobListResponse | JobsResponseMessages
    """

    return sync_detailed(
        tool_name=tool_name,
        client=client,
        include_unset=include_unset,
    ).parsed


async def asyncio_detailed(
    tool_name: str,
    *,
    client: AuthenticatedClient,
    include_unset: bool | Unset = True,
) -> Response[JobsJobListResponse | JobsResponseMessages]:
    """Returns the list of jobs defined for this Toolforge tool account.

    Args:
        tool_name (str):
        include_unset (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JobsJobListResponse | JobsResponseMessages]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        include_unset=include_unset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tool_name: str,
    *,
    client: AuthenticatedClient,
    include_unset: bool | Unset = True,
) -> JobsJobListResponse | JobsResponseMessages | None:
    """Returns the list of jobs defined for this Toolforge tool account.

    Args:
        tool_name (str):
        include_unset (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JobsJobListResponse | JobsResponseMessages
    """

    return (
        await asyncio_detailed(
            tool_name=tool_name,
            client=client,
            include_unset=include_unset,
        )
    ).parsed
