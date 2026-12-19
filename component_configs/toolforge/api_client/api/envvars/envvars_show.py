from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.envvars_get_response import EnvvarsGetResponse
from ...models.envvars_response_messages import EnvvarsResponseMessages
from ...types import Response


def _get_kwargs(
    toolname: str,
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/envvars/v1/tool/{toolname}/envvars/{name}".format(
            toolname=quote(str(toolname), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnvvarsGetResponse | EnvvarsResponseMessages | None:
    if response.status_code == 200:
        response_200 = EnvvarsGetResponse.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = EnvvarsResponseMessages.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = EnvvarsResponseMessages.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnvvarsGetResponse | EnvvarsResponseMessages]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    toolname: str,
    name: str,
    *,
    client: AuthenticatedClient,
) -> Response[EnvvarsGetResponse | EnvvarsResponseMessages]:
    """Show a specific envvar.

    Args:
        toolname (str):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvvarsGetResponse | EnvvarsResponseMessages]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        name=name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    toolname: str,
    name: str,
    *,
    client: AuthenticatedClient,
) -> EnvvarsGetResponse | EnvvarsResponseMessages | None:
    """Show a specific envvar.

    Args:
        toolname (str):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvvarsGetResponse | EnvvarsResponseMessages
    """

    return sync_detailed(
        toolname=toolname,
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    toolname: str,
    name: str,
    *,
    client: AuthenticatedClient,
) -> Response[EnvvarsGetResponse | EnvvarsResponseMessages]:
    """Show a specific envvar.

    Args:
        toolname (str):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvvarsGetResponse | EnvvarsResponseMessages]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        name=name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    toolname: str,
    name: str,
    *,
    client: AuthenticatedClient,
) -> EnvvarsGetResponse | EnvvarsResponseMessages | None:
    """Show a specific envvar.

    Args:
        toolname (str):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvvarsGetResponse | EnvvarsResponseMessages
    """

    return (
        await asyncio_detailed(
            toolname=toolname,
            name=name,
            client=client,
        )
    ).parsed
