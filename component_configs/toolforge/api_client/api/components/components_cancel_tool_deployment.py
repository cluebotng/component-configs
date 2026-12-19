from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_response_deployment import ApiResponseDeployment
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    toolname: str,
    deployment_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/components/v1/tool/{toolname}/deployment/{deployment_id}/cancel".format(
            toolname=quote(str(toolname), safe=""),
            deployment_id=quote(str(deployment_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApiResponseDeployment | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = ApiResponseDeployment.from_dict(response.json())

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
) -> Response[ApiResponseDeployment | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    toolname: str,
    deployment_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ApiResponseDeployment | HTTPValidationError]:
    """Cancel Tool Deployment

     Request cancellation of a deployment by ID.

    Args:
        toolname (str):
        deployment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiResponseDeployment | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        deployment_id=deployment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    toolname: str,
    deployment_id: str,
    *,
    client: AuthenticatedClient,
) -> ApiResponseDeployment | HTTPValidationError | None:
    """Cancel Tool Deployment

     Request cancellation of a deployment by ID.

    Args:
        toolname (str):
        deployment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiResponseDeployment | HTTPValidationError
    """

    return sync_detailed(
        toolname=toolname,
        deployment_id=deployment_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    toolname: str,
    deployment_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ApiResponseDeployment | HTTPValidationError]:
    """Cancel Tool Deployment

     Request cancellation of a deployment by ID.

    Args:
        toolname (str):
        deployment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiResponseDeployment | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        deployment_id=deployment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    toolname: str,
    deployment_id: str,
    *,
    client: AuthenticatedClient,
) -> ApiResponseDeployment | HTTPValidationError | None:
    """Cancel Tool Deployment

     Request cancellation of a deployment by ID.

    Args:
        toolname (str):
        deployment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiResponseDeployment | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            toolname=toolname,
            deployment_id=deployment_id,
            client=client,
        )
    ).parsed
