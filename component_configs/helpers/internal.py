import sys
from typing import Any

import yaml

from component_configs.files import StaticFile
from component_configs.settings import REPO_DIR, TARGET_USER
from component_configs.toolforge import Tool


def get_target_tools() -> list[str]:
    return sorted(path.stem for path in REPO_DIR.glob("*.yaml"))


def get_selected_tools(required_specific_tool: bool = False) -> list[Tool]:
    if required_specific_tool and TARGET_USER not in get_target_tools():
        print("TARGET_USER must be set to a known tool")
        sys.exit(1)

    return [Tool(tool_name) for tool_name in get_target_tools() if TARGET_USER is None or tool_name == TARGET_USER]


def check_task_result(tool: Tool, is_success: bool) -> None:
    if not is_success:
        tool.log("Deployment failed")
        if TARGET_USER:
            sys.exit(1)


def load_config_dir(name: str) -> dict[str, Any]:
    config = {}
    config_path = REPO_DIR / "config" / name
    if config_path.is_dir():
        for path in config_path.glob("*.yaml"):
            with path.open("r") as fh:
                config[path.stem] = yaml.safe_load(fh)
    return config


def get_static_files(target_tools: list[str]) -> dict[str, list[StaticFile]]:
    config = load_config_dir("static-files")
    global_entries = [StaticFile.from_values(entry) for entry in config.get("_global", [])]
    return {
        tool_name: global_entries + [StaticFile.from_values(entry) for entry in config.get(tool_name, [])]
        for tool_name in target_tools
    }
