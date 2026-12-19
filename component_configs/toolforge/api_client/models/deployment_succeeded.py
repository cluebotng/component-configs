from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentSucceeded")


@_attrs_define
class DeploymentSucceeded:
    """
    Attributes:
        deployment_id (str):
        source (Literal['deployments'] | Unset):  Default: 'deployments'.
        event_type (Literal['succeeded'] | Unset):  Default: 'succeeded'.
        datetime_ (datetime.datetime | Unset):
        user_name (str | Unset):  Default: ''.
        jobs (list[str] | Unset):
        builds (list[str] | Unset):
        description (str | Unset):  Default: ''.
    """

    deployment_id: str
    source: Literal["deployments"] | Unset = "deployments"
    event_type: Literal["succeeded"] | Unset = "succeeded"
    datetime_: datetime.datetime | Unset = UNSET
    user_name: str | Unset = ""
    jobs: list[str] | Unset = UNSET
    builds: list[str] | Unset = UNSET
    description: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployment_id = self.deployment_id

        source = self.source

        event_type = self.event_type

        datetime_: str | Unset = UNSET
        if not isinstance(self.datetime_, Unset):
            datetime_ = self.datetime_.isoformat()

        user_name = self.user_name

        jobs: list[str] | Unset = UNSET
        if not isinstance(self.jobs, Unset):
            jobs = self.jobs

        builds: list[str] | Unset = UNSET
        if not isinstance(self.builds, Unset):
            builds = self.builds

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deployment_id": deployment_id,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source
        if event_type is not UNSET:
            field_dict["event_type"] = event_type
        if datetime_ is not UNSET:
            field_dict["datetime"] = datetime_
        if user_name is not UNSET:
            field_dict["user_name"] = user_name
        if jobs is not UNSET:
            field_dict["jobs"] = jobs
        if builds is not UNSET:
            field_dict["builds"] = builds
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        deployment_id = d.pop("deployment_id")

        source = cast(Literal["deployments"] | Unset, d.pop("source", UNSET))
        if source != "deployments" and not isinstance(source, Unset):
            raise ValueError(f"source must match const 'deployments', got '{source}'")

        event_type = cast(Literal["succeeded"] | Unset, d.pop("event_type", UNSET))
        if event_type != "succeeded" and not isinstance(event_type, Unset):
            raise ValueError(f"event_type must match const 'succeeded', got '{event_type}'")

        _datetime_ = d.pop("datetime", UNSET)
        datetime_: datetime.datetime | Unset
        if isinstance(_datetime_, Unset):
            datetime_ = UNSET
        else:
            datetime_ = datetime.datetime.fromisoformat(_datetime_)

        user_name = d.pop("user_name", UNSET)

        jobs = cast(list[str], d.pop("jobs", UNSET))

        builds = cast(list[str], d.pop("builds", UNSET))

        description = d.pop("description", UNSET)

        deployment_succeeded = cls(
            deployment_id=deployment_id,
            source=source,
            event_type=event_type,
            datetime_=datetime_,
            user_name=user_name,
            jobs=jobs,
            builds=builds,
            description=description,
        )

        deployment_succeeded.additional_properties = d
        return deployment_succeeded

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
