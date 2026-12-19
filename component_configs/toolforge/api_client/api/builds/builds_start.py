from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.builds_build_parameters import BuildsBuildParameters
from ...models.builds_response_messages import BuildsResponseMessages
from ...models.builds_start_response import BuildsStartResponse
from ...types import Response


def _get_kwargs(
    toolname: str,
    *,
    body: BuildsBuildParameters,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/builds/v1/tool/{toolname}/builds".format(
            toolname=quote(str(toolname), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildsResponseMessages | BuildsStartResponse | None:
    if response.status_code == 200:
        response_200 = BuildsStartResponse.from_dict(response.json())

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
) -> Response[BuildsResponseMessages | BuildsStartResponse]:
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
    body: BuildsBuildParameters,
) -> Response[BuildsResponseMessages | BuildsStartResponse]:
    """
    Args:
        toolname (str):
        body (BuildsBuildParameters):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildsResponseMessages | BuildsStartResponse]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    toolname: str,
    *,
    client: AuthenticatedClient,
    body: BuildsBuildParameters,
) -> BuildsResponseMessages | BuildsStartResponse | None:
    """
    Args:
        toolname (str):
        body (BuildsBuildParameters):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildsResponseMessages | BuildsStartResponse
    """

    return sync_detailed(
        toolname=toolname,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    toolname: str,
    *,
    client: AuthenticatedClient,
    body: BuildsBuildParameters,
) -> Response[BuildsResponseMessages | BuildsStartResponse]:
    """
    Args:
        toolname (str):
        body (BuildsBuildParameters):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildsResponseMessages | BuildsStartResponse]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    toolname: str,
    *,
    client: AuthenticatedClient,
    body: BuildsBuildParameters,
) -> BuildsResponseMessages | BuildsStartResponse | None:
    """
    Args:
        toolname (str):
        body (BuildsBuildParameters):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildsResponseMessages | BuildsStartResponse
    """

    return (
        await asyncio_detailed(
            toolname=toolname,
            client=client,
            body=body,
        )
    ).parsed
