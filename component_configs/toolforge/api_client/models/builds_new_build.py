from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.builds_build_parameters import BuildsBuildParameters


T = TypeVar("T", bound="BuildsNewBuild")


@_attrs_define
class BuildsNewBuild:
    """
    Attributes:
        name (str | Unset):
        parameters (BuildsBuildParameters | Unset):
        resolved_ref (str | Unset):
    """

    name: str | Unset = UNSET
    parameters: BuildsBuildParameters | Unset = UNSET
    resolved_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        resolved_ref = self.resolved_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if resolved_ref is not UNSET:
            field_dict["resolved_ref"] = resolved_ref

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.builds_build_parameters import BuildsBuildParameters

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _parameters = d.pop("parameters", UNSET)
        parameters: BuildsBuildParameters | Unset
        if isinstance(_parameters, Unset):
            parameters = UNSET
        else:
            parameters = BuildsBuildParameters.from_dict(_parameters)

        resolved_ref = d.pop("resolved_ref", UNSET)

        builds_new_build = cls(
            name=name,
            parameters=parameters,
            resolved_ref=resolved_ref,
        )

        builds_new_build.additional_properties = d
        return builds_new_build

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
