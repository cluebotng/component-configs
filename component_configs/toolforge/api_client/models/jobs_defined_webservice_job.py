from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_defined_webservice_job_job_type import JobsDefinedWebserviceJobJobType
from ..models.jobs_email_option import JobsEmailOption
from ..models.jobs_storage_options_mount import JobsStorageOptionsMount
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jobs_common_job_status import JobsCommonJobStatus
    from ..models.jobs_http_health_check import JobsHttpHealthCheck
    from ..models.jobs_scheduled_job_status import JobsScheduledJobStatus
    from ..models.jobs_script_health_check import JobsScriptHealthCheck


T = TypeVar("T", bound="JobsDefinedWebserviceJob")


@_attrs_define
class JobsDefinedWebserviceJob:
    """
    Attributes:
        name (str): Unique name that identifies the job. Example: my-job.
        imagename (str): Container image the job uses. Example: tool-my-tool/tool-my-tool:latest.
        job_type (JobsDefinedWebserviceJobJobType):
        mount (JobsStorageOptionsMount | Unset): NFS mount configuration for the job. Default:
            JobsStorageOptionsMount.ALL. Example: none.
        memory (None | str | Unset): Job memory resource limit. Example: 1G.
        cpu (None | str | Unset): Job CPU resource limit. Example: 1.
        emails (JobsEmailOption | Unset): job emails setting. Example: all.
        image (str | Unset): Container image the job uses. Example: tool-my-tool/tool-my-tool:latest.
        image_state (str | Unset): Information about the image state, i.e, if it is stable, deprecated, or something
            else. Example: stable.
        status_short (str | Unset): Job status, short text. Example: Running..
        status_long (str | Unset): Job status, extended text. Example: Running since 30 seconds ago..
        status (JobsCommonJobStatus | JobsScheduledJobStatus | Unset): v2 of status_long|status_short, for standardized
            job status reporting
        cmd (str | Unset): Command that this job is executing. Empty means job uses image's webservice default command.
            Default: ''. Example: ./some-command.sh --with-args.
        port (int | Unset): Port exposed for the job Example: 8000.
        replicas (int | None | Unset): Number of replicas to be used for the job Example: 1.
        health_check (JobsHttpHealthCheck | JobsScriptHealthCheck | None | Unset): Health check configuration for the
            job
    """

    name: str
    imagename: str
    job_type: JobsDefinedWebserviceJobJobType
    mount: JobsStorageOptionsMount | Unset = JobsStorageOptionsMount.ALL
    memory: None | str | Unset = UNSET
    cpu: None | str | Unset = UNSET
    emails: JobsEmailOption | Unset = UNSET
    image: str | Unset = UNSET
    image_state: str | Unset = UNSET
    status_short: str | Unset = UNSET
    status_long: str | Unset = UNSET
    status: JobsCommonJobStatus | JobsScheduledJobStatus | Unset = UNSET
    cmd: str | Unset = ""
    port: int | Unset = UNSET
    replicas: int | None | Unset = UNSET
    health_check: JobsHttpHealthCheck | JobsScriptHealthCheck | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.jobs_common_job_status import JobsCommonJobStatus
        from ..models.jobs_http_health_check import JobsHttpHealthCheck
        from ..models.jobs_script_health_check import JobsScriptHealthCheck

        name = self.name

        imagename = self.imagename

        job_type = self.job_type.value

        mount: str | Unset = UNSET
        if not isinstance(self.mount, Unset):
            mount = self.mount.value

        memory: None | str | Unset
        if isinstance(self.memory, Unset):
            memory = UNSET
        else:
            memory = self.memory

        cpu: None | str | Unset
        if isinstance(self.cpu, Unset):
            cpu = UNSET
        else:
            cpu = self.cpu

        emails: str | Unset = UNSET
        if not isinstance(self.emails, Unset):
            emails = self.emails.value

        image = self.image

        image_state = self.image_state

        status_short = self.status_short

        status_long = self.status_long

        status: dict[str, Any] | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, JobsCommonJobStatus):
            status = self.status.to_dict()
        else:
            status = self.status.to_dict()

        cmd = self.cmd

        port = self.port

        replicas: int | None | Unset
        if isinstance(self.replicas, Unset):
            replicas = UNSET
        else:
            replicas = self.replicas

        health_check: dict[str, Any] | None | Unset
        if isinstance(self.health_check, Unset):
            health_check = UNSET
        elif isinstance(self.health_check, JobsScriptHealthCheck) or isinstance(self.health_check, JobsHttpHealthCheck):
            health_check = self.health_check.to_dict()
        else:
            health_check = self.health_check

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "imagename": imagename,
                "job_type": job_type,
            }
        )
        if mount is not UNSET:
            field_dict["mount"] = mount
        if memory is not UNSET:
            field_dict["memory"] = memory
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if emails is not UNSET:
            field_dict["emails"] = emails
        if image is not UNSET:
            field_dict["image"] = image
        if image_state is not UNSET:
            field_dict["image_state"] = image_state
        if status_short is not UNSET:
            field_dict["status_short"] = status_short
        if status_long is not UNSET:
            field_dict["status_long"] = status_long
        if status is not UNSET:
            field_dict["status"] = status
        if cmd is not UNSET:
            field_dict["cmd"] = cmd
        if port is not UNSET:
            field_dict["port"] = port
        if replicas is not UNSET:
            field_dict["replicas"] = replicas
        if health_check is not UNSET:
            field_dict["health_check"] = health_check

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.jobs_common_job_status import JobsCommonJobStatus
        from ..models.jobs_http_health_check import JobsHttpHealthCheck
        from ..models.jobs_scheduled_job_status import JobsScheduledJobStatus
        from ..models.jobs_script_health_check import JobsScriptHealthCheck

        d = dict(src_dict)
        name = d.pop("name")

        imagename = d.pop("imagename")

        job_type = JobsDefinedWebserviceJobJobType(d.pop("job_type"))

        _mount = d.pop("mount", UNSET)
        mount: JobsStorageOptionsMount | Unset
        if isinstance(_mount, Unset):
            mount = UNSET
        else:
            mount = JobsStorageOptionsMount(_mount)

        def _parse_memory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        memory = _parse_memory(d.pop("memory", UNSET))

        def _parse_cpu(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cpu = _parse_cpu(d.pop("cpu", UNSET))

        _emails = d.pop("emails", UNSET)
        emails: JobsEmailOption | Unset
        if isinstance(_emails, Unset):
            emails = UNSET
        else:
            emails = JobsEmailOption(_emails)

        image = d.pop("image", UNSET)

        image_state = d.pop("image_state", UNSET)

        status_short = d.pop("status_short", UNSET)

        status_long = d.pop("status_long", UNSET)

        def _parse_status(data: object) -> JobsCommonJobStatus | JobsScheduledJobStatus | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                status_type_0 = JobsCommonJobStatus.from_dict(data)

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            status_type_2 = JobsScheduledJobStatus.from_dict(data)

            return status_type_2

        status = _parse_status(d.pop("status", UNSET))

        cmd = d.pop("cmd", UNSET)

        port = d.pop("port", UNSET)

        def _parse_replicas(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        replicas = _parse_replicas(d.pop("replicas", UNSET))

        def _parse_health_check(data: object) -> JobsHttpHealthCheck | JobsScriptHealthCheck | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                health_check_type_0 = JobsScriptHealthCheck.from_dict(data)

                return health_check_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                health_check_type_1 = JobsHttpHealthCheck.from_dict(data)

                return health_check_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JobsHttpHealthCheck | JobsScriptHealthCheck | None | Unset, data)

        health_check = _parse_health_check(d.pop("health_check", UNSET))

        jobs_defined_webservice_job = cls(
            name=name,
            imagename=imagename,
            job_type=job_type,
            mount=mount,
            memory=memory,
            cpu=cpu,
            emails=emails,
            image=image,
            image_state=image_state,
            status_short=status_short,
            status_long=status_long,
            status=status,
            cmd=cmd,
            port=port,
            replicas=replicas,
            health_check=health_check,
        )

        jobs_defined_webservice_job.additional_properties = d
        return jobs_defined_webservice_job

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
