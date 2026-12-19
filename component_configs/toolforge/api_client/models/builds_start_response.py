from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.builds_new_build import BuildsNewBuild
    from ..models.builds_response_messages import BuildsResponseMessages


T = TypeVar("T", bound="BuildsStartResponse")


@_attrs_define
class BuildsStartResponse:
    """
    Attributes:
        messages (BuildsResponseMessages | Unset): Lists of messages by priority, note that there will be a warning here
            when the endpoint is being deprecated
            with information on how to proceed to update it.
        new_build (BuildsNewBuild | Unset):
    """

    messages: BuildsResponseMessages | Unset = UNSET
    new_build: BuildsNewBuild | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        new_build: dict[str, Any] | Unset = UNSET
        if not isinstance(self.new_build, Unset):
            new_build = self.new_build.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if messages is not UNSET:
            field_dict["messages"] = messages
        if new_build is not UNSET:
            field_dict["new_build"] = new_build

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.builds_new_build import BuildsNewBuild
        from ..models.builds_response_messages import BuildsResponseMessages

        d = dict(src_dict)
        _messages = d.pop("messages", UNSET)
        messages: BuildsResponseMessages | Unset
        if isinstance(_messages, Unset):
            messages = UNSET
        else:
            messages = BuildsResponseMessages.from_dict(_messages)

        _new_build = d.pop("new_build", UNSET)
        new_build: BuildsNewBuild | Unset
        if isinstance(_new_build, Unset):
            new_build = UNSET
        else:
            new_build = BuildsNewBuild.from_dict(_new_build)

        builds_start_response = cls(
            messages=messages,
            new_build=new_build,
        )

        builds_start_response.additional_properties = d
        return builds_start_response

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
