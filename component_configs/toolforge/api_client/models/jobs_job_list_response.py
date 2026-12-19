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


T = TypeVar("T", bound="JobsJobListResponse")


@_attrs_define
class JobsJobListResponse:
    """
    Attributes:
        jobs (list[JobsDefinedContinuousJob | JobsDefinedOneOffJob | JobsDefinedScheduledJob | JobsDefinedWebserviceJob]
            | Unset):
        messages (JobsResponseMessages | Unset): Lists of messages by priority, note that there will be a warning here
            when the endpoint is being deprecated
            with information on how to proceed to update it.
    """

    jobs: (
        list[JobsDefinedContinuousJob | JobsDefinedOneOffJob | JobsDefinedScheduledJob | JobsDefinedWebserviceJob]
        | Unset
    ) = UNSET
    messages: JobsResponseMessages | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.jobs_defined_continuous_job import JobsDefinedContinuousJob
        from ..models.jobs_defined_one_off_job import JobsDefinedOneOffJob
        from ..models.jobs_defined_scheduled_job import JobsDefinedScheduledJob

        jobs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.jobs, Unset):
            jobs = []
            for jobs_item_data in self.jobs:
                jobs_item: dict[str, Any]
                if (
                    isinstance(jobs_item_data, JobsDefinedOneOffJob)
                    or isinstance(jobs_item_data, JobsDefinedScheduledJob)
                    or isinstance(jobs_item_data, JobsDefinedContinuousJob)
                ):
                    jobs_item = jobs_item_data.to_dict()
                else:
                    jobs_item = jobs_item_data.to_dict()

                jobs.append(jobs_item)

        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if jobs is not UNSET:
            field_dict["jobs"] = jobs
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
        _jobs = d.pop("jobs", UNSET)
        jobs: (
            list[JobsDefinedContinuousJob | JobsDefinedOneOffJob | JobsDefinedScheduledJob | JobsDefinedWebserviceJob]
            | Unset
        ) = UNSET
        if _jobs is not UNSET:
            jobs = []
            for jobs_item_data in _jobs:

                def _parse_jobs_item(
                    data: object,
                ) -> (
                    JobsDefinedContinuousJob | JobsDefinedOneOffJob | JobsDefinedScheduledJob | JobsDefinedWebserviceJob
                ):
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        jobs_item_type_0 = JobsDefinedOneOffJob.from_dict(data)

                        return jobs_item_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        jobs_item_type_1 = JobsDefinedScheduledJob.from_dict(data)

                        return jobs_item_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        jobs_item_type_2 = JobsDefinedContinuousJob.from_dict(data)

                        return jobs_item_type_2
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    if not isinstance(data, dict):
                        raise TypeError()
                    jobs_item_type_3 = JobsDefinedWebserviceJob.from_dict(data)

                    return jobs_item_type_3

                jobs_item = _parse_jobs_item(jobs_item_data)

                jobs.append(jobs_item)

        _messages = d.pop("messages", UNSET)
        messages: JobsResponseMessages | Unset
        if isinstance(_messages, Unset):
            messages = UNSET
        else:
            messages = JobsResponseMessages.from_dict(_messages)

        jobs_job_list_response = cls(
            jobs=jobs,
            messages=messages,
        )

        jobs_job_list_response.additional_properties = d
        return jobs_job_list_response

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
