from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_response_deployment import ApiResponseDeployment
from ...models.deployment_create_request import DeploymentCreateRequest
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    toolname: str,
    *,
    body: DeploymentCreateRequest | None | Unset = UNSET,
    force_build: bool | Unset = False,
    force_run: bool | Unset = False,
    x_toolforge_user: str | Unset = "",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_toolforge_user, Unset):
        headers["x-toolforge-user"] = x_toolforge_user

    params: dict[str, Any] = {}

    params["force-build"] = force_build

    params["force-run"] = force_run

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/components/v1/tool/{toolname}/deployment".format(
            toolname=quote(str(toolname), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, DeploymentCreateRequest):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    *,
    client: AuthenticatedClient,
    body: DeploymentCreateRequest | None | Unset = UNSET,
    force_build: bool | Unset = False,
    force_run: bool | Unset = False,
    x_toolforge_user: str | Unset = "",
) -> Response[ApiResponseDeployment | HTTPValidationError]:
    """Create Tool Deployment

     Create a new tool deployment.

    Args:
        toolname (str):
        force_build (bool | Unset): By default the component is only rebuilt if there was a change
            in the source code and there's no build for that same commit. To force a re-build
            regardless of the source code status, use force-build Default: False.
        force_run (bool | Unset): By default an already running component is not restarted if
            there are no changes to the run parameters. To force a re-run regardless of the run
            parameters, use force-run Default: False.
        x_toolforge_user (str | Unset):  Default: ''.
        body (DeploymentCreateRequest | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiResponseDeployment | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        body=body,
        force_build=force_build,
        force_run=force_run,
        x_toolforge_user=x_toolforge_user,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    toolname: str,
    *,
    client: AuthenticatedClient,
    body: DeploymentCreateRequest | None | Unset = UNSET,
    force_build: bool | Unset = False,
    force_run: bool | Unset = False,
    x_toolforge_user: str | Unset = "",
) -> ApiResponseDeployment | HTTPValidationError | None:
    """Create Tool Deployment

     Create a new tool deployment.

    Args:
        toolname (str):
        force_build (bool | Unset): By default the component is only rebuilt if there was a change
            in the source code and there's no build for that same commit. To force a re-build
            regardless of the source code status, use force-build Default: False.
        force_run (bool | Unset): By default an already running component is not restarted if
            there are no changes to the run parameters. To force a re-run regardless of the run
            parameters, use force-run Default: False.
        x_toolforge_user (str | Unset):  Default: ''.
        body (DeploymentCreateRequest | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiResponseDeployment | HTTPValidationError
    """

    return sync_detailed(
        toolname=toolname,
        client=client,
        body=body,
        force_build=force_build,
        force_run=force_run,
        x_toolforge_user=x_toolforge_user,
    ).parsed


async def asyncio_detailed(
    toolname: str,
    *,
    client: AuthenticatedClient,
    body: DeploymentCreateRequest | None | Unset = UNSET,
    force_build: bool | Unset = False,
    force_run: bool | Unset = False,
    x_toolforge_user: str | Unset = "",
) -> Response[ApiResponseDeployment | HTTPValidationError]:
    """Create Tool Deployment

     Create a new tool deployment.

    Args:
        toolname (str):
        force_build (bool | Unset): By default the component is only rebuilt if there was a change
            in the source code and there's no build for that same commit. To force a re-build
            regardless of the source code status, use force-build Default: False.
        force_run (bool | Unset): By default an already running component is not restarted if
            there are no changes to the run parameters. To force a re-run regardless of the run
            parameters, use force-run Default: False.
        x_toolforge_user (str | Unset):  Default: ''.
        body (DeploymentCreateRequest | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiResponseDeployment | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        toolname=toolname,
        body=body,
        force_build=force_build,
        force_run=force_run,
        x_toolforge_user=x_toolforge_user,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    toolname: str,
    *,
    client: AuthenticatedClient,
    body: DeploymentCreateRequest | None | Unset = UNSET,
    force_build: bool | Unset = False,
    force_run: bool | Unset = False,
    x_toolforge_user: str | Unset = "",
) -> ApiResponseDeployment | HTTPValidationError | None:
    """Create Tool Deployment

     Create a new tool deployment.

    Args:
        toolname (str):
        force_build (bool | Unset): By default the component is only rebuilt if there was a change
            in the source code and there's no build for that same commit. To force a re-build
            regardless of the source code status, use force-build Default: False.
        force_run (bool | Unset): By default an already running component is not restarted if
            there are no changes to the run parameters. To force a re-run regardless of the run
            parameters, use force-run Default: False.
        x_toolforge_user (str | Unset):  Default: ''.
        body (DeploymentCreateRequest | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiResponseDeployment | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            toolname=toolname,
            client=client,
            body=body,
            force_build=force_build,
            force_run=force_run,
            x_toolforge_user=x_toolforge_user,
        )
    ).parsed
