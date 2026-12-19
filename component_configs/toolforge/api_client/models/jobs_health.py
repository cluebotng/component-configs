from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_health_status import JobsHealthStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="JobsHealth")


@_attrs_define
class JobsHealth:
    """
    Attributes:
        status (JobsHealthStatus | Unset):
        message (str | Unset):
    """

    status: JobsHealthStatus | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: JobsHealthStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = JobsHealthStatus(_status)

        message = d.pop("message", UNSET)

        jobs_health = cls(
            status=status,
            message=message,
        )

        jobs_health.additional_properties = d
        return jobs_health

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
