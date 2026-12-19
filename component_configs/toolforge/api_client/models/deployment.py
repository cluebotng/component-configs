from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deployment_state import DeploymentState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deployment_builds import DeploymentBuilds
    from ..models.deployment_runs import DeploymentRuns
    from ..models.tool_config import ToolConfig


T = TypeVar("T", bound="Deployment")


@_attrs_define
class Deployment:
    """
    Attributes:
        deploy_id (str):
        creation_time (str):
        builds (DeploymentBuilds):
        runs (DeploymentRuns):
        description (str | Unset): Human-readable context describing what was deployed and why. Default: ''.
        tool_config (None | ToolConfig | Unset):
        status (DeploymentState | Unset):
        long_status (str | Unset):  Default: ''.
        force_build (bool | Unset):  Default: False.
        force_run (bool | Unset):  Default: False.
    """

    deploy_id: str
    creation_time: str
    builds: DeploymentBuilds
    runs: DeploymentRuns
    description: str | Unset = ""
    tool_config: None | ToolConfig | Unset = UNSET
    status: DeploymentState | Unset = UNSET
    long_status: str | Unset = ""
    force_build: bool | Unset = False
    force_run: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.tool_config import ToolConfig

        deploy_id = self.deploy_id

        creation_time = self.creation_time

        builds = self.builds.to_dict()

        runs = self.runs.to_dict()

        description = self.description

        tool_config: dict[str, Any] | None | Unset
        if isinstance(self.tool_config, Unset):
            tool_config = UNSET
        elif isinstance(self.tool_config, ToolConfig):
            tool_config = self.tool_config.to_dict()
        else:
            tool_config = self.tool_config

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        long_status = self.long_status

        force_build = self.force_build

        force_run = self.force_run

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deploy_id": deploy_id,
                "creation_time": creation_time,
                "builds": builds,
                "runs": runs,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if tool_config is not UNSET:
            field_dict["tool_config"] = tool_config
        if status is not UNSET:
            field_dict["status"] = status
        if long_status is not UNSET:
            field_dict["long_status"] = long_status
        if force_build is not UNSET:
            field_dict["force_build"] = force_build
        if force_run is not UNSET:
            field_dict["force_run"] = force_run

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.deployment_builds import DeploymentBuilds
        from ..models.deployment_runs import DeploymentRuns
        from ..models.tool_config import ToolConfig

        d = dict(src_dict)
        deploy_id = d.pop("deploy_id")

        creation_time = d.pop("creation_time")

        builds = DeploymentBuilds.from_dict(d.pop("builds"))

        runs = DeploymentRuns.from_dict(d.pop("runs"))

        description = d.pop("description", UNSET)

        def _parse_tool_config(data: object) -> None | ToolConfig | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tool_config_type_0 = ToolConfig.from_dict(data)

                return tool_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ToolConfig | Unset, data)

        tool_config = _parse_tool_config(d.pop("tool_config", UNSET))

        _status = d.pop("status", UNSET)
        status: DeploymentState | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = DeploymentState(_status)

        long_status = d.pop("long_status", UNSET)

        force_build = d.pop("force_build", UNSET)

        force_run = d.pop("force_run", UNSET)

        deployment = cls(
            deploy_id=deploy_id,
            creation_time=creation_time,
            builds=builds,
            runs=runs,
            description=description,
            tool_config=tool_config,
            status=status,
            long_status=long_status,
            force_build=force_build,
            force_run=force_run,
        )

        deployment.additional_properties = d
        return deployment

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
