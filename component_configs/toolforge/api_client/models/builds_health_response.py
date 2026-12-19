from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.builds_health_response_status import BuildsHealthResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.builds_response_messages import BuildsResponseMessages


T = TypeVar("T", bound="BuildsHealthResponse")


@_attrs_define
class BuildsHealthResponse:
    """
    Attributes:
        messages (BuildsResponseMessages | Unset): Lists of messages by priority, note that there will be a warning here
            when the endpoint is being deprecated
            with information on how to proceed to update it.
        status (BuildsHealthResponseStatus | Unset):
    """

    messages: BuildsResponseMessages | Unset = UNSET
    status: BuildsHealthResponseStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if messages is not UNSET:
            field_dict["messages"] = messages
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.builds_response_messages import BuildsResponseMessages

        d = dict(src_dict)
        _messages = d.pop("messages", UNSET)
        messages: BuildsResponseMessages | Unset
        if isinstance(_messages, Unset):
            messages = UNSET
        else:
            messages = BuildsResponseMessages.from_dict(_messages)

        _status = d.pop("status", UNSET)
        status: BuildsHealthResponseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BuildsHealthResponseStatus(_status)

        builds_health_response = cls(
            messages=messages,
            status=status,
        )

        builds_health_response.additional_properties = d
        return builds_health_response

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
