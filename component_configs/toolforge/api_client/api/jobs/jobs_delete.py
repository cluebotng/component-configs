from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.jobs_delete_response import JobsDeleteResponse
from ...models.jobs_response_messages import JobsResponseMessages
from ...types import Response


def _get_kwargs(
    tool_name: str,
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/jobs/v1/tool/{tool_name}/jobs/{id}".format(
            tool_name=quote(str(tool_name), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> JobsDeleteResponse | JobsResponseMessages | None:
    if response.status_code == 200:
        response_200 = JobsDeleteResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = JobsResponseMessages.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = JobsResponseMessages.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = JobsResponseMessages.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[JobsDeleteResponse | JobsResponseMessages]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tool_name: str,
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[JobsDeleteResponse | JobsResponseMessages]:
    """Stop and delete the specified job from this Toolforge tool account.

    Args:
        tool_name (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JobsDeleteResponse | JobsResponseMessages]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tool_name: str,
    id: str,
    *,
    client: AuthenticatedClient,
) -> JobsDeleteResponse | JobsResponseMessages | None:
    """Stop and delete the specified job from this Toolforge tool account.

    Args:
        tool_name (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JobsDeleteResponse | JobsResponseMessages
    """

    return sync_detailed(
        tool_name=tool_name,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    tool_name: str,
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[JobsDeleteResponse | JobsResponseMessages]:
    """Stop and delete the specified job from this Toolforge tool account.

    Args:
        tool_name (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JobsDeleteResponse | JobsResponseMessages]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tool_name: str,
    id: str,
    *,
    client: AuthenticatedClient,
) -> JobsDeleteResponse | JobsResponseMessages | None:
    """Stop and delete the specified job from this Toolforge tool account.

    Args:
        tool_name (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JobsDeleteResponse | JobsResponseMessages
    """

    return (
        await asyncio_detailed(
            tool_name=tool_name,
            id=id,
            client=client,
        )
    ).parsed
