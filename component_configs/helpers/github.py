from typing import TYPE_CHECKING, Any

import yaml

from component_configs.settings import REPO_DIR

if TYPE_CHECKING:
    from component_configs.toolforge.tool import Tool


def _fabric_task(
    tool_name: str,
    task: str,
    needs: list[str],
    argument: str | None = None,
    condition: str | None = None,
) -> dict[str, Any]:
    job: dict[str, Any] = {}
    if needs:
        job["needs"] = list(needs)
    if condition:
        job["if"] = condition
    job["uses"] = "./.github/workflows/execute-fabric.yml"
    job["with"] = {"tool": tool_name, "task": task}
    if argument:
        job["with"]["argument"] = argument
    job["secrets"] = {"ssh_key": "${{ secrets.CI_SSH_KEY }}"}
    return job


def _dologmsg_task(
    tool_name: str,
    needs: list[str],
    status: str,
    condition: str | None = None,
) -> dict[str, Any]:
    return _fabric_task(
        tool_name,
        "dologmsg",
        needs,
        f"--message='Deployment {status}: "
        "${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }} "
        "(https://github.com/cluebotng/component-configs/commits/${{ github.sha || github.ref }})'",
        condition,
    )


def generate_workflow(tool_name: str) -> str:
    deployment_jobs = [
        "update-network-policies",
        "update-component-config",
        "execute-deployment",
        "update-static-files",
    ]
    workflow = {
        "name": tool_name,
        "on": {
            "push": {
                "branches": ["main"],
                "paths": [
                    f"{tool_name}.yaml",
                    "config/general.yaml",
                    f"config/network-policies/{tool_name}.yaml",
                ],
            },
            "workflow_dispatch": {},
        },
        "concurrency": {"group": tool_name},
        "jobs": {
            "update-network-policies": _fabric_task(tool_name, "update-network-policies", []),
            "update-component-config": _fabric_task(tool_name, "update-component-config", deployment_jobs[:1]),
            "execute-deployment": _fabric_task(tool_name, "execute-deployment", deployment_jobs[:2]),
            "update-static-files": _fabric_task(tool_name, "update-static-files", deployment_jobs[:3]),
            "dologmsg-success": _dologmsg_task(tool_name, deployment_jobs, "completed"),
            "dologmsg-failure": _dologmsg_task(tool_name, deployment_jobs, "failed", "${{ failure() }}"),
        },
    }
    return yaml.dump(workflow, sort_keys=False, width=float("inf"))


def write_workflow(tool: "Tool") -> None:
    target_file = REPO_DIR / ".github" / "workflows" / f"{tool.name}.yaml"
    target_file.parent.mkdir(parents=True, exist_ok=True)
    target_file.write_text(generate_workflow(tool.name))
