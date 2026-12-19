from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_health_check_type import JobsHealthCheckType

T = TypeVar("T", bound="JobsScriptHealthCheck")


@_attrs_define
class JobsScriptHealthCheck:
    """Health check implemented as a script that runs inside the container

    Attributes:
        type_ (JobsHealthCheckType):
        script (str):
    """

    type_: JobsHealthCheckType
    script: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        script = self.script

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "script": script,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = JobsHealthCheckType(d.pop("type"))

        script = d.pop("script")

        jobs_script_health_check = cls(
            type_=type_,
            script=script,
        )

        jobs_script_health_check.additional_properties = d
        return jobs_script_health_check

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
