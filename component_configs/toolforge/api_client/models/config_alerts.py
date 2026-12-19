from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigAlerts")


@_attrs_define
class ConfigAlerts:
    """
    Attributes:
        notify (bool | Unset): Enable if you want to receive notification emails for tool alerts (beta feature) Default:
            False.
    """

    notify: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        notify = self.notify

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if notify is not UNSET:
            field_dict["notify"] = notify

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        notify = d.pop("notify", UNSET)

        config_alerts = cls(
            notify=notify,
        )

        return config_alerts
