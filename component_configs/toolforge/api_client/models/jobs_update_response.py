from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jobs_response_messages import JobsResponseMessages


T = TypeVar("T", bound="JobsUpdateResponse")


@_attrs_define
class JobsUpdateResponse:
    """
    Attributes:
        messages (JobsResponseMessages | Unset): Lists of messages by priority, note that there will be a warning here
            when the endpoint is being deprecated
            with information on how to proceed to update it.
        job_changed (bool | Unset):
    """

    messages: JobsResponseMessages | Unset = UNSET
    job_changed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        job_changed = self.job_changed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if messages is not UNSET:
            field_dict["messages"] = messages
        if job_changed is not UNSET:
            field_dict["job_changed"] = job_changed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.jobs_response_messages import JobsResponseMessages

        d = dict(src_dict)
        _messages = d.pop("messages", UNSET)
        messages: JobsResponseMessages | Unset
        if isinstance(_messages, Unset):
            messages = UNSET
        else:
            messages = JobsResponseMessages.from_dict(_messages)

        job_changed = d.pop("job_changed", UNSET)

        jobs_update_response = cls(
            messages=messages,
            job_changed=job_changed,
        )

        jobs_update_response.additional_properties = d
        return jobs_update_response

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
