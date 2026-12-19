from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.config_alerts import ConfigAlerts


T = TypeVar("T", bound="ConfigDefaults")


@_attrs_define
class ConfigDefaults:
    """
    Attributes:
        alerts (ConfigAlerts | Unset):
    """

    alerts: ConfigAlerts | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        alerts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.alerts, Unset):
            alerts = self.alerts.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if alerts is not UNSET:
            field_dict["alerts"] = alerts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.config_alerts import ConfigAlerts

        d = dict(src_dict)
        _alerts = d.pop("alerts", UNSET)
        alerts: ConfigAlerts | Unset
        if isinstance(_alerts, Unset):
            alerts = UNSET
        else:
            alerts = ConfigAlerts.from_dict(_alerts)

        config_defaults = cls(
            alerts=alerts,
        )

        return config_defaults
