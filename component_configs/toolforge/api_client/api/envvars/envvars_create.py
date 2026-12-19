from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.envvars_envvar import EnvvarsEnvvar
from ...models.envvars_get_response import EnvvarsGetResponse
from ...models.envvars_response_messages import EnvvarsResponseMessages
from ...types import Response


def _get_kwargs(
    toolname: str,
    *,
    body: EnvvarsEnvvar,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/envvars/v1/tool/{toolname}/envvars".format(
            toolname=quote(str(toolname), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnvvarsGetResponse | EnvvarsResponseMessages | None:
    if response.status_code == 200:
        response_200 = EnvvarsGetResponse.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = EnvvarsResponseMessages.from_dict(response.json())

        return response_403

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
    *,
    client: AuthenticatedClient,
    body: EnvvarsEnvvar,
) -> Response[EnvvarsGetResponse | EnvvarsResponseMessages]:
    """Create/update an envvar.

    Args:
        toolname (str):
        body (EnvvarsEnvvar):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvvarsGetResponse | EnvvarsResponseMessages]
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
    body: EnvvarsEnvvar,
) -> EnvvarsGetResponse | EnvvarsResponseMessages | None:
    """Create/update an envvar.

    Args:
        toolname (str):
        body (EnvvarsEnvvar):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvvarsGetResponse | EnvvarsResponseMessages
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
    body: EnvvarsEnvvar,
) -> Response[EnvvarsGetResponse | EnvvarsResponseMessages]:
    """Create/update an envvar.

    Args:
        toolname (str):
        body (EnvvarsEnvvar):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvvarsGetResponse | EnvvarsResponseMessages]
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
    body: EnvvarsEnvvar,
) -> EnvvarsGetResponse | EnvvarsResponseMessages | None:
    """Create/update an envvar.

    Args:
        toolname (str):
        body (EnvvarsEnvvar):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvvarsGetResponse | EnvvarsResponseMessages
    """

    return (
        await asyncio_detailed(
            toolname=toolname,
            client=client,
            body=body,
        )
    ).parsed
