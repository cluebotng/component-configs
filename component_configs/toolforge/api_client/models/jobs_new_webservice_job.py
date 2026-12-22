from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_email_option import JobsEmailOption
from ..models.jobs_new_webservice_job_job_type import JobsNewWebserviceJobJobType
from ..models.jobs_storage_options_mount import JobsStorageOptionsMount
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jobs_http_health_check import JobsHttpHealthCheck
    from ..models.jobs_script_health_check import JobsScriptHealthCheck


T = TypeVar("T", bound="JobsNewWebserviceJob")


@_attrs_define
class JobsNewWebserviceJob:
    """
    Attributes:
        name (str): Unique name that identifies the job. Defaults to 'webservice' if omitted. Default: 'webservice'.
            Example: webservice.
        imagename (str): Container image the job uses. Example: tool-my-tool/tool-my-tool:latest.
        job_type (JobsNewWebserviceJobJobType):
        mount (JobsStorageOptionsMount | Unset): NFS mount configuration for the job. Default:
            JobsStorageOptionsMount.ALL. Example: none.
        memory (None | str | Unset): Job memory resource limit. Example: 1G.
        cpu (None | str | Unset): Job CPU resource limit. Example: 1.
        emails (JobsEmailOption | Unset): job emails setting. Example: all.
        cmd (str | Unset): Command that this job is executing. Leave empty to use the image's webservice default
            command. Default: ''. Example: ./some-command.sh --with-args.
        port (int | Unset): Port to expose for the job. Defaults to the image's webservice default port (8000 if the
            image defines none). Default: 8000. Example: 8000.
        replicas (int | None | Unset): Number of replicas to be used for the job Example: 1.
        health_check (JobsHttpHealthCheck | JobsScriptHealthCheck | None | Unset): Health check configuration for the
            job
    """

    imagename: str
    job_type: JobsNewWebserviceJobJobType
    name: str = "webservice"
    mount: JobsStorageOptionsMount | Unset = JobsStorageOptionsMount.ALL
    memory: None | str | Unset = UNSET
    cpu: None | str | Unset = UNSET
    emails: JobsEmailOption | Unset = UNSET
    cmd: str | Unset = ""
    port: int | Unset = 8000
    replicas: int | None | Unset = UNSET
    health_check: JobsHttpHealthCheck | JobsScriptHealthCheck | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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
        from ..models.jobs_http_health_check import JobsHttpHealthCheck
        from ..models.jobs_script_health_check import JobsScriptHealthCheck

        d = dict(src_dict)
        name = d.pop("name")

        imagename = d.pop("imagename")

        job_type = JobsNewWebserviceJobJobType(d.pop("job_type"))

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

        jobs_new_webservice_job = cls(
            name=name,
            imagename=imagename,
            job_type=job_type,
            mount=mount,
            memory=memory,
            cpu=cpu,
            emails=emails,
            cmd=cmd,
            port=port,
            replicas=replicas,
            health_check=health_check,
        )

        jobs_new_webservice_job.additional_properties = d
        return jobs_new_webservice_job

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
