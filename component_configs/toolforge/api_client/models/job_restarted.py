from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JobRestarted")


@_attrs_define
class JobRestarted:
    """
    Attributes:
        job_name (str):
        source (Literal['jobs'] | Unset):  Default: 'jobs'.
        event_type (Literal['restarted'] | Unset):  Default: 'restarted'.
        datetime_ (datetime.datetime | Unset):
        user_name (str | Unset):  Default: ''.
    """

    job_name: str
    source: Literal["jobs"] | Unset = "jobs"
    event_type: Literal["restarted"] | Unset = "restarted"
    datetime_: datetime.datetime | Unset = UNSET
    user_name: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_name = self.job_name

        source = self.source

        event_type = self.event_type

        datetime_: str | Unset = UNSET
        if not isinstance(self.datetime_, Unset):
            datetime_ = self.datetime_.isoformat()

        user_name = self.user_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "job_name": job_name,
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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        job_name = d.pop("job_name")

        source = cast(Literal["jobs"] | Unset, d.pop("source", UNSET))
        if source != "jobs" and not isinstance(source, Unset):
            raise ValueError(f"source must match const 'jobs', got '{source}'")

        event_type = cast(Literal["restarted"] | Unset, d.pop("event_type", UNSET))
        if event_type != "restarted" and not isinstance(event_type, Unset):
            raise ValueError(f"event_type must match const 'restarted', got '{event_type}'")

        _datetime_ = d.pop("datetime", UNSET)
        datetime_: datetime.datetime | Unset
        if isinstance(_datetime_, Unset):
            datetime_ = UNSET
        else:
            datetime_ = datetime.datetime.fromisoformat(_datetime_)

        user_name = d.pop("user_name", UNSET)

        job_restarted = cls(
            job_name=job_name,
            source=source,
            event_type=event_type,
            datetime_=datetime_,
            user_name=user_name,
        )

        job_restarted.additional_properties = d
        return job_restarted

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
