from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_response_tool_config import ApiResponseToolConfig
from ...models.http_validation_error import HTTPValidationError
from ...models.tool_config import ToolConfig
from ...types import Response


def _get_kwargs(
    toolname: str,
    *,
    body: ToolConfig,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/components/v1/tool/{toolname}/config".format(
            toolname=quote(str(toolname), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApiResponseToolConfig | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = ApiResponseToolConfig.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ApiResponseToolConfig | HTTPValidationError]:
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
    body: ToolConfig,
) -> Response[ApiResponseToolConfig | HTTPValidationError]:
    """Update Tool Config

     Update or create the configuration for a specific tool.

    Args:
        toolname (str):
        body (ToolConfig):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiResponseToolConfig | HTTPValidationError]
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
    body: ToolConfig,
) -> ApiResponseToolConfig | HTTPValidationError | None:
    """Update Tool Config

     Update or create the configuration for a specific tool.

    Args:
        toolname (str):
        body (ToolConfig):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiResponseToolConfig | HTTPValidationError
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
    body: ToolConfig,
) -> Response[ApiResponseToolConfig | HTTPValidationError]:
    """Update Tool Config

     Update or create the configuration for a specific tool.

    Args:
        toolname (str):
        body (ToolConfig):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiResponseToolConfig | HTTPValidationError]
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
    body: ToolConfig,
) -> ApiResponseToolConfig | HTTPValidationError | None:
    """Update Tool Config

     Update or create the configuration for a specific tool.

    Args:
        toolname (str):
        body (ToolConfig):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiResponseToolConfig | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            toolname=toolname,
            client=client,
            body=body,
        )
    ).parsed
