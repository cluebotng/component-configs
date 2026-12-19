from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deployment_run_state import DeploymentRunState
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentRunInfo")


@_attrs_define
class DeploymentRunInfo:
    """
    Attributes:
        run_status (DeploymentRunState): These are the states a run can be in.

            A run being an execution of a component (ex. running a continuous job, or creating a new scheduled job).
        run_long_status (str | Unset):  Default: ''.
    """

    run_status: DeploymentRunState
    run_long_status: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        run_status = self.run_status.value

        run_long_status = self.run_long_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "run_status": run_status,
            }
        )
        if run_long_status is not UNSET:
            field_dict["run_long_status"] = run_long_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        run_status = DeploymentRunState(d.pop("run_status"))

        run_long_status = d.pop("run_long_status", UNSET)

        deployment_run_info = cls(
            run_status=run_status,
            run_long_status=run_long_status,
        )

        deployment_run_info.additional_properties = d
        return deployment_run_info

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
