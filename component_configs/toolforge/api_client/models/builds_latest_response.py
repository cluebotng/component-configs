from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.builds_build import BuildsBuild
    from ..models.builds_response_messages import BuildsResponseMessages


T = TypeVar("T", bound="BuildsLatestResponse")


@_attrs_define
class BuildsLatestResponse:
    """
    Attributes:
        build (BuildsBuild | Unset):
        messages (BuildsResponseMessages | Unset): Lists of messages by priority, note that there will be a warning here
            when the endpoint is being deprecated
            with information on how to proceed to update it.
    """

    build: BuildsBuild | Unset = UNSET
    messages: BuildsResponseMessages | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build: dict[str, Any] | Unset = UNSET
        if not isinstance(self.build, Unset):
            build = self.build.to_dict()

        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if build is not UNSET:
            field_dict["build"] = build
        if messages is not UNSET:
            field_dict["messages"] = messages

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.builds_build import BuildsBuild
        from ..models.builds_response_messages import BuildsResponseMessages

        d = dict(src_dict)
        _build = d.pop("build", UNSET)
        build: BuildsBuild | Unset
        if isinstance(_build, Unset):
            build = UNSET
        else:
            build = BuildsBuild.from_dict(_build)

        _messages = d.pop("messages", UNSET)
        messages: BuildsResponseMessages | Unset
        if isinstance(_messages, Unset):
            messages = UNSET
        else:
            messages = BuildsResponseMessages.from_dict(_messages)

        builds_latest_response = cls(
            build=build,
            messages=messages,
        )

        builds_latest_response.additional_properties = d
        return builds_latest_response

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
