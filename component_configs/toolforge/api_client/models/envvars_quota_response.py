from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.envvars_envvars_quota import EnvvarsEnvvarsQuota
    from ..models.envvars_response_messages import EnvvarsResponseMessages


T = TypeVar("T", bound="EnvvarsQuotaResponse")


@_attrs_define
class EnvvarsQuotaResponse:
    """
    Attributes:
        messages (EnvvarsResponseMessages | Unset): Lists of messages by priority, note that there will be a warning
            here when the endpoint is being deprecated
            with information on how to proceed to update it.
        quota (EnvvarsEnvvarsQuota | Unset):
    """

    messages: EnvvarsResponseMessages | Unset = UNSET
    quota: EnvvarsEnvvarsQuota | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        quota: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quota, Unset):
            quota = self.quota.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if messages is not UNSET:
            field_dict["messages"] = messages
        if quota is not UNSET:
            field_dict["quota"] = quota

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.envvars_envvars_quota import EnvvarsEnvvarsQuota
        from ..models.envvars_response_messages import EnvvarsResponseMessages

        d = dict(src_dict)
        _messages = d.pop("messages", UNSET)
        messages: EnvvarsResponseMessages | Unset
        if isinstance(_messages, Unset):
            messages = UNSET
        else:
            messages = EnvvarsResponseMessages.from_dict(_messages)

        _quota = d.pop("quota", UNSET)
        quota: EnvvarsEnvvarsQuota | Unset
        if isinstance(_quota, Unset):
            quota = UNSET
        else:
            quota = EnvvarsEnvvarsQuota.from_dict(_quota)

        envvars_quota_response = cls(
            messages=messages,
            quota=quota,
        )

        envvars_quota_response.additional_properties = d
        return envvars_quota_response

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
