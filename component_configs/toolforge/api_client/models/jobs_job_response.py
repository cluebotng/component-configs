from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jobs_defined_continuous_job import JobsDefinedContinuousJob
    from ..models.jobs_defined_one_off_job import JobsDefinedOneOffJob
    from ..models.jobs_defined_scheduled_job import JobsDefinedScheduledJob
    from ..models.jobs_defined_webservice_job import JobsDefinedWebserviceJob
    from ..models.jobs_response_messages import JobsResponseMessages


T = TypeVar("T", bound="JobsJobResponse")


@_attrs_define
class JobsJobResponse:
    """
    Attributes:
        job (JobsDefinedContinuousJob | JobsDefinedOneOffJob | JobsDefinedScheduledJob | JobsDefinedWebserviceJob |
            Unset):
        messages (JobsResponseMessages | Unset): Lists of messages by priority, note that there will be a warning here
            when the endpoint is being deprecated
            with information on how to proceed to update it.
    """

    job: (
        JobsDefinedContinuousJob | JobsDefinedOneOffJob | JobsDefinedScheduledJob | JobsDefinedWebserviceJob | Unset
    ) = UNSET
    messages: JobsResponseMessages | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.jobs_defined_continuous_job import JobsDefinedContinuousJob
        from ..models.jobs_defined_one_off_job import JobsDefinedOneOffJob
        from ..models.jobs_defined_scheduled_job import JobsDefinedScheduledJob

        job: dict[str, Any] | Unset
        if isinstance(self.job, Unset):
            job = UNSET
        elif (
            isinstance(self.job, JobsDefinedOneOffJob)
            or isinstance(self.job, JobsDefinedScheduledJob)
            or isinstance(self.job, JobsDefinedContinuousJob)
        ):
            job = self.job.to_dict()
        else:
            job = self.job.to_dict()

        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if job is not UNSET:
            field_dict["job"] = job
        if messages is not UNSET:
            field_dict["messages"] = messages

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.jobs_defined_continuous_job import JobsDefinedContinuousJob
        from ..models.jobs_defined_one_off_job import JobsDefinedOneOffJob
        from ..models.jobs_defined_scheduled_job import JobsDefinedScheduledJob
        from ..models.jobs_defined_webservice_job import JobsDefinedWebserviceJob
        from ..models.jobs_response_messages import JobsResponseMessages

        d = dict(src_dict)

        def _parse_job(
            data: object,
        ) -> (
            JobsDefinedContinuousJob | JobsDefinedOneOffJob | JobsDefinedScheduledJob | JobsDefinedWebserviceJob | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_type_0 = JobsDefinedOneOffJob.from_dict(data)

                return job_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_type_1 = JobsDefinedScheduledJob.from_dict(data)

                return job_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_type_2 = JobsDefinedContinuousJob.from_dict(data)

                return job_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            job_type_3 = JobsDefinedWebserviceJob.from_dict(data)

            return job_type_3

        job = _parse_job(d.pop("job", UNSET))

        _messages = d.pop("messages", UNSET)
        messages: JobsResponseMessages | Unset
        if isinstance(_messages, Unset):
            messages = UNSET
        else:
            messages = JobsResponseMessages.from_dict(_messages)

        jobs_job_response = cls(
            job=job,
            messages=messages,
        )

        jobs_job_response.additional_properties = d
        return jobs_job_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
