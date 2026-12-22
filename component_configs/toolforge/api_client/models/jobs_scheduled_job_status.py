from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_status_short import JobsStatusShort
from ..types import UNSET, Unset

T = TypeVar("T", bound="JobsScheduledJobStatus")


@_attrs_define
class JobsScheduledJobStatus:
    """
    Attributes:
        short (JobsStatusShort): Short strings representing a job's status
        duration (str): This shows an estimate of how long a job has been in the current status Example: 24d24h59m45s.
        messages (list[Any] | Unset): This field is for more detailed explanation of a job's status Example:
            ['scheduling', 'initializing', 'exitcode 1'].
        up_to_date (bool | Unset): User's can bypass toolforge to directly modify resources in their runtime namespace.
            This field is to report if such changes were made resulting in the copy of the job in
            the runtime being different from what the user submitted during creation
        previous_schedule (str | Unset): datetime string of the prev time the job was triggered (iso8601) Example:
            2025-08-27T10:07:48Z.
        next_schedule (str | Unset): datetime string of the next time the job will be triggered (iso8601) Example:
            2025-08-28T10:07:48Z.
    """

    short: JobsStatusShort
    duration: str
    messages: list[Any] | Unset = UNSET
    up_to_date: bool | Unset = UNSET
    previous_schedule: str | Unset = UNSET
    next_schedule: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        short = self.short.value

        duration = self.duration

        messages: list[Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages

        up_to_date = self.up_to_date

        previous_schedule = self.previous_schedule

        next_schedule = self.next_schedule

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "short": short,
                "duration": duration,
            }
        )
        if messages is not UNSET:
            field_dict["messages"] = messages
        if up_to_date is not UNSET:
            field_dict["up_to_date"] = up_to_date
        if previous_schedule is not UNSET:
            field_dict["previous_schedule"] = previous_schedule
        if next_schedule is not UNSET:
            field_dict["next_schedule"] = next_schedule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        short = JobsStatusShort(d.pop("short"))

        duration = d.pop("duration")

        messages = cast(list[Any], d.pop("messages", UNSET))

        up_to_date = d.pop("up_to_date", UNSET)

        previous_schedule = d.pop("previous_schedule", UNSET)

        next_schedule = d.pop("next_schedule", UNSET)

        jobs_scheduled_job_status = cls(
            short=short,
            duration=duration,
            messages=messages,
            up_to_date=up_to_date,
            previous_schedule=previous_schedule,
            next_schedule=next_schedule,
        )

        jobs_scheduled_job_status.additional_properties = d
        return jobs_scheduled_job_status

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
