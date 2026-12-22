from component_configs.toolforge.api import unwrap
from component_configs.toolforge.api_client.api.jobs import jobs_flush, jobs_list, jobs_restart
from component_configs.toolforge.api_client.models import (
    JobsDefinedContinuousJob,
    JobsFlushResponse,
    JobsJobListResponse,
    JobsRestartResponse,
)
from component_configs.toolforge.base import ToolforgeComponent


class Jobs(ToolforgeComponent):
    def flush(self) -> None:
        self.tool.log("Flushing all jobs")
        unwrap(jobs_flush.sync_detailed(self.tool.name, client=self.tool.api), JobsFlushResponse)

    def get_continuous_jobs(self) -> list[str]:
        response = unwrap(jobs_list.sync_detailed(self.tool.name, client=self.tool.api), JobsJobListResponse)
        return [job.name for job in response.jobs or [] if isinstance(job, JobsDefinedContinuousJob)]

    def restart_job(self, name: str) -> None:
        self.tool.log(f"Restarting job {name}")
        unwrap(jobs_restart.sync_detailed(self.tool.name, name, client=self.tool.api), JobsRestartResponse)
