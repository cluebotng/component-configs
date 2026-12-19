from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.builds_build_status import BuildsBuildStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.builds_build_parameters import BuildsBuildParameters


T = TypeVar("T", bound="BuildsBuild")


@_attrs_define
class BuildsBuild:
    """
    Attributes:
        message (str | Unset):
        status (BuildsBuildStatus | Unset):
        build_id (str | Unset):
        destination_image (str | Unset):
        end_time (str | Unset):
        is_outdated (bool | Unset):
        parameters (BuildsBuildParameters | Unset):
        resolved_ref (str | Unset):
        start_time (str | Unset):
    """

    message: str | Unset = UNSET
    status: BuildsBuildStatus | Unset = UNSET
    build_id: str | Unset = UNSET
    destination_image: str | Unset = UNSET
    end_time: str | Unset = UNSET
    is_outdated: bool | Unset = UNSET
    parameters: BuildsBuildParameters | Unset = UNSET
    resolved_ref: str | Unset = UNSET
    start_time: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        build_id = self.build_id

        destination_image = self.destination_image

        end_time = self.end_time

        is_outdated = self.is_outdated

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        resolved_ref = self.resolved_ref

        start_time = self.start_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message
        if status is not UNSET:
            field_dict["status"] = status
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if destination_image is not UNSET:
            field_dict["destination_image"] = destination_image
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if is_outdated is not UNSET:
            field_dict["is_outdated"] = is_outdated
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if resolved_ref is not UNSET:
            field_dict["resolved_ref"] = resolved_ref
        if start_time is not UNSET:
            field_dict["start_time"] = start_time

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.builds_build_parameters import BuildsBuildParameters

        d = dict(src_dict)
        message = d.pop("message", UNSET)

        _status = d.pop("status", UNSET)
        status: BuildsBuildStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BuildsBuildStatus(_status)

        build_id = d.pop("build_id", UNSET)

        destination_image = d.pop("destination_image", UNSET)

        end_time = d.pop("end_time", UNSET)

        is_outdated = d.pop("is_outdated", UNSET)

        _parameters = d.pop("parameters", UNSET)
        parameters: BuildsBuildParameters | Unset
        if isinstance(_parameters, Unset):
            parameters = UNSET
        else:
            parameters = BuildsBuildParameters.from_dict(_parameters)

        resolved_ref = d.pop("resolved_ref", UNSET)

        start_time = d.pop("start_time", UNSET)

        builds_build = cls(
            message=message,
            status=status,
            build_id=build_id,
            destination_image=destination_image,
            end_time=end_time,
            is_outdated=is_outdated,
            parameters=parameters,
            resolved_ref=resolved_ref,
            start_time=start_time,
        )

        builds_build.additional_properties = d
        return builds_build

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
