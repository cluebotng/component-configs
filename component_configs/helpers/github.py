from typing import TYPE_CHECKING

from component_configs.settings import REPO_DIR

if TYPE_CHECKING:
    from component_configs.toolforge.tool import Tool


def generate_workflow(tool_name: str) -> str:
    def _job(name: str, task: str, needs: list[str], argument: str | None = None, condition: str | None = None) -> str:
        job = f"  {name}:\n"
        if needs:
            job += f"    needs: [{', '.join(needs)}]\n"
        if condition:
            job += f"    if: {condition}\n"
        job += "    uses: ./.github/workflows/execute-fabric.yml\n"
        job += "    with:\n"
        job += f"      user: '{tool_name}'\n"
        job += f"      task: {task}\n"
        if argument:
            job += f"      argument: {argument}\n"
        job += "    secrets:\n"
        job += "      ssh_key: ${{ secrets.CI_SSH_KEY }}\n"
        return job

    def _dologmsg_argument(status: str) -> str:
        return (
            f"\"--message='Deployment {status}: "
            "${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }} "
            "(https://github.com/cluebotng/component-configs/commits/${{ github.sha || github.ref }})'\""
        )

    deployment_jobs = ["update-network-policies", "update-component-config", "execute-deployment"]

    config = f"name: '{tool_name}'\n"
    config += "on: { push: { branches: [ main ], paths: [ "
    config += f"'{tool_name}.yaml', "
    config += "'config/general.yaml', "
    config += f"'config/network-policies/{tool_name}.yaml', "
    config += "] }, workflow_dispatch: { } }\n"
    config += f"concurrency:\n  group: {tool_name}\n"
    config += "jobs:\n"
    config += _job("update-network-policies", "update-network-policies", [])
    config += _job("update-component-config", "update-component-config", deployment_jobs[:1])
    config += _job("execute-deployment", "execute-deployment", deployment_jobs[:2])
    config += _job("dologmsg-success", "dologmsg", deployment_jobs, _dologmsg_argument("completed"))
    config += _job("dologmsg-failure", "dologmsg", deployment_jobs, _dologmsg_argument("failed"), "${{ failure() }}")
    return config


def write_workflow(tool: "Tool") -> None:
    target_file = REPO_DIR / ".github" / "workflows" / f"{tool.name}.yaml"
    target_file.parent.mkdir(parents=True, exist_ok=True)
    target_file.write_text(generate_workflow(tool.name))
