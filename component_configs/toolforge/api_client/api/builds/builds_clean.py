from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.builds_clean_response import BuildsCleanResponse
from ...models.builds_response_messages import BuildsResponseMessages
from ...types import Response


def _get_kwargs(
    toolname: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/builds/v1/tool/{toolname}/clean".format(
            toolname=quote(str(toolname), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildsCleanResponse | BuildsResponseMessages | None:
    if response.status_code == 200:
        response_200 = BuildsCleanResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = BuildsResponseMessages.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = BuildsResponseMessages.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildsCleanResponse | BuildsResponseMessages]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    toolname: str,
    *,
    client: AuthenticatedClient,
) -> Response[BuildsCleanResponse | BuildsResponseMessages]:
    """
    Args:
        toolname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildsCleanResponse | BuildsResponseMessages]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    toolname: str,
    *,
    client: AuthenticatedClient,
) -> BuildsCleanResponse | BuildsResponseMessages | None:
    """
    Args:
        toolname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildsCleanResponse | BuildsResponseMessages
    """

    return sync_detailed(
        toolname=toolname,
        client=client,
    ).parsed


async def asyncio_detailed(
    toolname: str,
    *,
    client: AuthenticatedClient,
) -> Response[BuildsCleanResponse | BuildsResponseMessages]:
    """
    Args:
        toolname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildsCleanResponse | BuildsResponseMessages]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    toolname: str,
    *,
    client: AuthenticatedClient,
) -> BuildsCleanResponse | BuildsResponseMessages | None:
    """
    Args:
        toolname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildsCleanResponse | BuildsResponseMessages
    """

    return (
        await asyncio_detailed(
            toolname=toolname,
            client=client,
        )
    ).parsed
