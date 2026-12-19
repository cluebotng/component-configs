from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.jobs_new_continuous_job import JobsNewContinuousJob
from ...models.jobs_new_one_off_job import JobsNewOneOffJob
from ...models.jobs_new_scheduled_job import JobsNewScheduledJob
from ...models.jobs_new_webservice_job import JobsNewWebserviceJob
from ...models.jobs_response_messages import JobsResponseMessages
from ...models.jobs_update_response import JobsUpdateResponse
from ...types import Response


def _get_kwargs(
    tool_name: str,
    *,
    body: JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob | JobsNewWebserviceJob,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/jobs/v1/tool/{tool_name}/jobs".format(
            tool_name=quote(str(tool_name), safe=""),
        ),
    }

    if (
        isinstance(body, JobsNewOneOffJob)
        or isinstance(body, JobsNewScheduledJob)
        or isinstance(body, JobsNewContinuousJob)
    ):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> JobsResponseMessages | JobsUpdateResponse | None:
    if response.status_code == 200:
        response_200 = JobsUpdateResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = JobsResponseMessages.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = JobsResponseMessages.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[JobsResponseMessages | JobsUpdateResponse]:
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
    body: JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob | JobsNewWebserviceJob,
) -> Response[JobsResponseMessages | JobsUpdateResponse]:
    """Updates an existing job or creates a new job for this Toolforge tool account

    Args:
        tool_name (str):
        body (JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob |
            JobsNewWebserviceJob):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JobsResponseMessages | JobsUpdateResponse]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tool_name: str,
    *,
    client: AuthenticatedClient,
    body: JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob | JobsNewWebserviceJob,
) -> JobsResponseMessages | JobsUpdateResponse | None:
    """Updates an existing job or creates a new job for this Toolforge tool account

    Args:
        tool_name (str):
        body (JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob |
            JobsNewWebserviceJob):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JobsResponseMessages | JobsUpdateResponse
    """

    return sync_detailed(
        tool_name=tool_name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    tool_name: str,
    *,
    client: AuthenticatedClient,
    body: JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob | JobsNewWebserviceJob,
) -> Response[JobsResponseMessages | JobsUpdateResponse]:
    """Updates an existing job or creates a new job for this Toolforge tool account

    Args:
        tool_name (str):
        body (JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob |
            JobsNewWebserviceJob):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JobsResponseMessages | JobsUpdateResponse]
    """

    kwargs = _get_kwargs(
        tool_name=tool_name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tool_name: str,
    *,
    client: AuthenticatedClient,
    body: JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob | JobsNewWebserviceJob,
) -> JobsResponseMessages | JobsUpdateResponse | None:
    """Updates an existing job or creates a new job for this Toolforge tool account

    Args:
        tool_name (str):
        body (JobsNewContinuousJob | JobsNewOneOffJob | JobsNewScheduledJob |
            JobsNewWebserviceJob):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JobsResponseMessages | JobsUpdateResponse
    """

    return (
        await asyncio_detailed(
            tool_name=tool_name,
            client=client,
            body=body,
        )
    ).parsed
