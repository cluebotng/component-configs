from component_configs.toolforge.api import unwrap
from component_configs.toolforge.api_client.api.jobs import jobs_flush
from component_configs.toolforge.api_client.models import JobsFlushResponse
from component_configs.toolforge.base import ToolforgeComponent


class Jobs(ToolforgeComponent):
    def flush(self) -> None:
        self.tool.log("Flushing all jobs")
        unwrap(jobs_flush.sync_detailed(self.tool.name, client=self.tool.api), JobsFlushResponse)
