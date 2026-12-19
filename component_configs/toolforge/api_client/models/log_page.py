from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deployment_created import DeploymentCreated
    from ..models.deployment_failed import DeploymentFailed
    from ..models.deployment_succeeded import DeploymentSucceeded
    from ..models.job_created import JobCreated
    from ..models.job_deleted import JobDeleted
    from ..models.job_restarted import JobRestarted
    from ..models.job_updated import JobUpdated
    from ..models.next_page_ref import NextPageRef
    from ..models.run_log import RunLog


T = TypeVar("T", bound="LogPage")


@_attrs_define
class LogPage:
    """
    Attributes:
        logs (list[DeploymentCreated | DeploymentFailed | DeploymentSucceeded | JobCreated | JobDeleted | JobRestarted |
            JobUpdated | RunLog]):
        next_ (NextPageRef | None | Unset):
    """

    logs: list[
        DeploymentCreated
        | DeploymentFailed
        | DeploymentSucceeded
        | JobCreated
        | JobDeleted
        | JobRestarted
        | JobUpdated
        | RunLog
    ]
    next_: NextPageRef | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.deployment_created import DeploymentCreated
        from ..models.deployment_failed import DeploymentFailed
        from ..models.deployment_succeeded import DeploymentSucceeded
        from ..models.job_deleted import JobDeleted
        from ..models.job_restarted import JobRestarted
        from ..models.job_updated import JobUpdated
        from ..models.next_page_ref import NextPageRef
        from ..models.run_log import RunLog

        logs = []
        for logs_item_data in self.logs:
            logs_item: dict[str, Any]
            if (
                isinstance(logs_item_data, RunLog)
                or isinstance(logs_item_data, DeploymentCreated)
                or isinstance(logs_item_data, DeploymentSucceeded)
                or isinstance(logs_item_data, DeploymentFailed)
                or isinstance(logs_item_data, JobUpdated)
                or isinstance(logs_item_data, JobRestarted)
                or isinstance(logs_item_data, JobDeleted)
            ):
                logs_item = logs_item_data.to_dict()
            else:
                logs_item = logs_item_data.to_dict()

            logs.append(logs_item)

        next_: dict[str, Any] | None | Unset
        if isinstance(self.next_, Unset):
            next_ = UNSET
        elif isinstance(self.next_, NextPageRef):
            next_ = self.next_.to_dict()
        else:
            next_ = self.next_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "logs": logs,
            }
        )
        if next_ is not UNSET:
            field_dict["next"] = next_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.deployment_created import DeploymentCreated
        from ..models.deployment_failed import DeploymentFailed
        from ..models.deployment_succeeded import DeploymentSucceeded
        from ..models.job_created import JobCreated
        from ..models.job_deleted import JobDeleted
        from ..models.job_restarted import JobRestarted
        from ..models.job_updated import JobUpdated
        from ..models.next_page_ref import NextPageRef
        from ..models.run_log import RunLog

        d = dict(src_dict)
        logs = []
        _logs = d.pop("logs")
        for logs_item_data in _logs:

            def _parse_logs_item(
                data: object,
            ) -> (
                DeploymentCreated
                | DeploymentFailed
                | DeploymentSucceeded
                | JobCreated
                | JobDeleted
                | JobRestarted
                | JobUpdated
                | RunLog
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    logs_item_type_0 = RunLog.from_dict(data)

                    return logs_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    logs_item_type_1_type_0 = DeploymentCreated.from_dict(data)

                    return logs_item_type_1_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    logs_item_type_1_type_1 = DeploymentSucceeded.from_dict(data)

                    return logs_item_type_1_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    logs_item_type_1_type_2 = DeploymentFailed.from_dict(data)

                    return logs_item_type_1_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    logs_item_type_2_type_0 = JobUpdated.from_dict(data)

                    return logs_item_type_2_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    logs_item_type_2_type_1 = JobRestarted.from_dict(data)

                    return logs_item_type_2_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    logs_item_type_2_type_2 = JobDeleted.from_dict(data)

                    return logs_item_type_2_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                logs_item_type_2_type_3 = JobCreated.from_dict(data)

                return logs_item_type_2_type_3

            logs_item = _parse_logs_item(logs_item_data)

            logs.append(logs_item)

        def _parse_next_(data: object) -> NextPageRef | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                next_type_0 = NextPageRef.from_dict(data)

                return next_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NextPageRef | None | Unset, data)

        next_ = _parse_next_(d.pop("next", UNSET))

        log_page = cls(
            logs=logs,
            next_=next_,
        )

        log_page.additional_properties = d
        return log_page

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
