from component_configs.toolforge.base import ToolforgeComponent


class Jobs(ToolforgeComponent):
    def flush(self) -> None:
        self.tool.log("Flushing all jobs")
        self.tool.toolforge("jobs", "flush")
