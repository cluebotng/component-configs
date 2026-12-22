from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_email_option import JobsEmailOption
from ..models.jobs_new_continuous_job_job_type import JobsNewContinuousJobJobType
from ..models.jobs_new_continuous_job_port_protocol import JobsNewContinuousJobPortProtocol
from ..models.jobs_storage_options_mount import JobsStorageOptionsMount
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jobs_http_health_check import JobsHttpHealthCheck
    from ..models.jobs_script_health_check import JobsScriptHealthCheck


T = TypeVar("T", bound="JobsNewContinuousJob")


@_attrs_define
class JobsNewContinuousJob:
    """
    Attributes:
        name (str): Unique name that identifies the job. Example: my-job.
        imagename (str): Container image the job uses. Example: tool-my-tool/tool-my-tool:latest.
        cmd (str): Command that this job is executing. Example: ./some-command.sh --with-args.
        mount (JobsStorageOptionsMount | Unset): NFS mount configuration for the job. Default:
            JobsStorageOptionsMount.ALL. Example: none.
        memory (None | str | Unset): Job memory resource limit. Example: 1G.
        cpu (None | str | Unset): Job CPU resource limit. Example: 1.
        emails (JobsEmailOption | Unset): job emails setting. Example: all.
        filelog (bool | Unset): Whether this job uses filelog or not. Default: False. Example: False.
        filelog_stdout (None | str | Unset): Path to the stdout file log. Example: logs/my-job.out.
        filelog_stderr (None | str | Unset): Path to the stderr file log. Example: logs/my-job.err.
        continuous (bool | Unset): If a job should be always running.
            This is deprecated and is only here for backward compatibility.
            Use job_type instead.
             Example: True.
        job_type (JobsNewContinuousJobJobType | Unset):
        replicas (int | None | Unset): Number of replicas to be used for the job Example: 1.
        port (int | None | Unset): If passed, it will make this port available internally for other jobs (and externally
            under https/443 if `publish` is also passed) Example: 8080.
        port_protocol (JobsNewContinuousJobPortProtocol | Unset): Protocol for the port exposed by the job Default:
            JobsNewContinuousJobPortProtocol.TCP. Example: tcp.
        publish (str | Unset): Indicates if this job is exposed to the internet via https://{toolname}.toolforge.org by
            specifying the path.
            Only the root path '/' is supported for now
             Example: /.
        health_check (JobsHttpHealthCheck | JobsScriptHealthCheck | None | Unset): Health check configuration for the
            job
    """

    name: str
    imagename: str
    cmd: str
    mount: JobsStorageOptionsMount | Unset = JobsStorageOptionsMount.ALL
    memory: None | str | Unset = UNSET
    cpu: None | str | Unset = UNSET
    emails: JobsEmailOption | Unset = UNSET
    filelog: bool | Unset = False
    filelog_stdout: None | str | Unset = UNSET
    filelog_stderr: None | str | Unset = UNSET
    continuous: bool | Unset = UNSET
    job_type: JobsNewContinuousJobJobType | Unset = UNSET
    replicas: int | None | Unset = UNSET
    port: int | None | Unset = UNSET
    port_protocol: JobsNewContinuousJobPortProtocol | Unset = JobsNewContinuousJobPortProtocol.TCP
    publish: str | Unset = UNSET
    health_check: JobsHttpHealthCheck | JobsScriptHealthCheck | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.jobs_http_health_check import JobsHttpHealthCheck
        from ..models.jobs_script_health_check import JobsScriptHealthCheck

        name = self.name

        imagename = self.imagename

        cmd = self.cmd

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

        filelog = self.filelog

        filelog_stdout: None | str | Unset
        if isinstance(self.filelog_stdout, Unset):
            filelog_stdout = UNSET
        else:
            filelog_stdout = self.filelog_stdout

        filelog_stderr: None | str | Unset
        if isinstance(self.filelog_stderr, Unset):
            filelog_stderr = UNSET
        else:
            filelog_stderr = self.filelog_stderr

        continuous = self.continuous

        job_type: str | Unset = UNSET
        if not isinstance(self.job_type, Unset):
            job_type = self.job_type.value

        replicas: int | None | Unset
        if isinstance(self.replicas, Unset):
            replicas = UNSET
        else:
            replicas = self.replicas

        port: int | None | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        port_protocol: str | Unset = UNSET
        if not isinstance(self.port_protocol, Unset):
            port_protocol = self.port_protocol.value

        publish = self.publish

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
                "cmd": cmd,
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
        if filelog is not UNSET:
            field_dict["filelog"] = filelog
        if filelog_stdout is not UNSET:
            field_dict["filelog_stdout"] = filelog_stdout
        if filelog_stderr is not UNSET:
            field_dict["filelog_stderr"] = filelog_stderr
        if continuous is not UNSET:
            field_dict["continuous"] = continuous
        if job_type is not UNSET:
            field_dict["job_type"] = job_type
        if replicas is not UNSET:
            field_dict["replicas"] = replicas
        if port is not UNSET:
            field_dict["port"] = port
        if port_protocol is not UNSET:
            field_dict["port_protocol"] = port_protocol
        if publish is not UNSET:
            field_dict["publish"] = publish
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

        cmd = d.pop("cmd")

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

        filelog = d.pop("filelog", UNSET)

        def _parse_filelog_stdout(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filelog_stdout = _parse_filelog_stdout(d.pop("filelog_stdout", UNSET))

        def _parse_filelog_stderr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filelog_stderr = _parse_filelog_stderr(d.pop("filelog_stderr", UNSET))

        continuous = d.pop("continuous", UNSET)

        _job_type = d.pop("job_type", UNSET)
        job_type: JobsNewContinuousJobJobType | Unset
        if isinstance(_job_type, Unset):
            job_type = UNSET
        else:
            job_type = JobsNewContinuousJobJobType(_job_type)

        def _parse_replicas(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        replicas = _parse_replicas(d.pop("replicas", UNSET))

        def _parse_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        _port_protocol = d.pop("port_protocol", UNSET)
        port_protocol: JobsNewContinuousJobPortProtocol | Unset
        if isinstance(_port_protocol, Unset):
            port_protocol = UNSET
        else:
            port_protocol = JobsNewContinuousJobPortProtocol(_port_protocol)

        publish = d.pop("publish", UNSET)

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

        jobs_new_continuous_job = cls(
            name=name,
            imagename=imagename,
            cmd=cmd,
            mount=mount,
            memory=memory,
            cpu=cpu,
            emails=emails,
            filelog=filelog,
            filelog_stdout=filelog_stdout,
            filelog_stderr=filelog_stderr,
            continuous=continuous,
            job_type=job_type,
            replicas=replicas,
            port=port,
            port_protocol=port_protocol,
            publish=publish,
            health_check=health_check,
        )

        jobs_new_continuous_job.additional_properties = d
        return jobs_new_continuous_job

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
