from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from component_configs.toolforge.tool import Tool


class ToolforgeComponent:
    def __init__(self, tool: "Tool"):
        self.tool = tool
