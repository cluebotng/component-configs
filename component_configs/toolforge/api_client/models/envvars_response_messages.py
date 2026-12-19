from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnvvarsResponseMessages")


@_attrs_define
class EnvvarsResponseMessages:
    """Lists of messages by priority, note that there will be a warning here when the endpoint is being deprecated
    with information on how to proceed to update it.

        Attributes:
            error (list[str] | Unset):
            info (list[str] | Unset):
            warning (list[str] | Unset):
    """

    error: list[str] | Unset = UNSET
    info: list[str] | Unset = UNSET
    warning: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error: list[str] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error

        info: list[str] | Unset = UNSET
        if not isinstance(self.info, Unset):
            info = self.info

        warning: list[str] | Unset = UNSET
        if not isinstance(self.warning, Unset):
            warning = self.warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if info is not UNSET:
            field_dict["info"] = info
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        error = cast(list[str], d.pop("error", UNSET))

        info = cast(list[str], d.pop("info", UNSET))

        warning = cast(list[str], d.pop("warning", UNSET))

        envvars_response_messages = cls(
            error=error,
            info=info,
            warning=warning,
        )

        envvars_response_messages.additional_properties = d
        return envvars_response_messages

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
