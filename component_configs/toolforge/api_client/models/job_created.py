from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JobCreated")


@_attrs_define
class JobCreated:
    """
    Attributes:
        message (str):
        job_name (str):
        message_format (Literal['json'] | Unset):  Default: 'json'.
        source (Literal['jobs'] | Unset):  Default: 'jobs'.
        event_type (Literal['created'] | Unset):  Default: 'created'.
        datetime_ (datetime.datetime | Unset):
        user_name (str | Unset):  Default: ''.
    """

    message: str
    job_name: str
    message_format: Literal["json"] | Unset = "json"
    source: Literal["jobs"] | Unset = "jobs"
    event_type: Literal["created"] | Unset = "created"
    datetime_: datetime.datetime | Unset = UNSET
    user_name: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        job_name = self.job_name

        message_format = self.message_format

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
                "message": message,
                "job_name": job_name,
            }
        )
        if message_format is not UNSET:
            field_dict["message_format"] = message_format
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
        message = d.pop("message")

        job_name = d.pop("job_name")

        message_format = cast(Literal["json"] | Unset, d.pop("message_format", UNSET))
        if message_format != "json" and not isinstance(message_format, Unset):
            raise ValueError(f"message_format must match const 'json', got '{message_format}'")

        source = cast(Literal["jobs"] | Unset, d.pop("source", UNSET))
        if source != "jobs" and not isinstance(source, Unset):
            raise ValueError(f"source must match const 'jobs', got '{source}'")

        event_type = cast(Literal["created"] | Unset, d.pop("event_type", UNSET))
        if event_type != "created" and not isinstance(event_type, Unset):
            raise ValueError(f"event_type must match const 'created', got '{event_type}'")

        _datetime_ = d.pop("datetime", UNSET)
        datetime_: datetime.datetime | Unset
        if isinstance(_datetime_, Unset):
            datetime_ = UNSET
        else:
            datetime_ = datetime.datetime.fromisoformat(_datetime_)

        user_name = d.pop("user_name", UNSET)

        job_created = cls(
            message=message,
            job_name=job_name,
            message_format=message_format,
            source=source,
            event_type=event_type,
            datetime_=datetime_,
            user_name=user_name,
        )

        job_created.additional_properties = d
        return job_created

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
