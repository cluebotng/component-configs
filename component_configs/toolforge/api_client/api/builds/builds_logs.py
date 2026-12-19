from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.builds_build_log import BuildsBuildLog
from ...models.builds_response_messages import BuildsResponseMessages
from ...types import UNSET, Response, Unset


def _get_kwargs(
    toolname: str,
    id: str,
    *,
    follow: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["follow"] = follow

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/builds/v1/tool/{toolname}/builds/{id}/logs".format(
            toolname=quote(str(toolname), safe=""),
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildsBuildLog | BuildsResponseMessages | None:
    if response.status_code == 200:
        response_200 = BuildsBuildLog.from_dict(response.text)

        return response_200

    if response.status_code == 400:
        response_400 = BuildsResponseMessages.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = BuildsResponseMessages.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = BuildsResponseMessages.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = BuildsResponseMessages.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildsBuildLog | BuildsResponseMessages]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    toolname: str,
    id: str,
    *,
    client: AuthenticatedClient,
    follow: bool | Unset = False,
) -> Response[BuildsBuildLog | BuildsResponseMessages]:
    """
    Args:
        toolname (str):
        id (str):
        follow (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildsBuildLog | BuildsResponseMessages]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        id=id,
        follow=follow,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    toolname: str,
    id: str,
    *,
    client: AuthenticatedClient,
    follow: bool | Unset = False,
) -> BuildsBuildLog | BuildsResponseMessages | None:
    """
    Args:
        toolname (str):
        id (str):
        follow (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildsBuildLog | BuildsResponseMessages
    """

    return sync_detailed(
        toolname=toolname,
        id=id,
        client=client,
        follow=follow,
    ).parsed


async def asyncio_detailed(
    toolname: str,
    id: str,
    *,
    client: AuthenticatedClient,
    follow: bool | Unset = False,
) -> Response[BuildsBuildLog | BuildsResponseMessages]:
    """
    Args:
        toolname (str):
        id (str):
        follow (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildsBuildLog | BuildsResponseMessages]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        id=id,
        follow=follow,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    toolname: str,
    id: str,
    *,
    client: AuthenticatedClient,
    follow: bool | Unset = False,
) -> BuildsBuildLog | BuildsResponseMessages | None:
    """
    Args:
        toolname (str):
        id (str):
        follow (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildsBuildLog | BuildsResponseMessages
    """

    return (
        await asyncio_detailed(
            toolname=toolname,
            id=id,
            client=client,
            follow=follow,
        )
    ).parsed
