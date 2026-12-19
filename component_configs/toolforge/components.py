import io
import json
import time
from typing import Any

from component_configs.settings import REPO_DIR, TARGET_TOOL, TOOLFORGE_PUBLIC_API_URL
from component_configs.toolforge.api import raise_for_status_with_no_url, session
from component_configs.toolforge.base import ToolforgeComponent

IN_PROGRESS_STATES = ["pending", "running"]


class Components(ToolforgeComponent):
    @property
    def api_url(self) -> str:
        return f"{TOOLFORGE_PUBLIC_API_URL}/components/v1/tool/{self.tool.name}/deployment"

    def update_config(self) -> None:
        self.tool.log("Applying component config")
        with (REPO_DIR / f"{self.tool.name}.yaml").open("r") as fh:
            self.tool.toolforge("components", "config", "create", in_stream=io.StringIO(fh.read()))

    def get_deploy_token(self) -> str | None:
        ret = self.tool.toolforge("components", "deploy-token", "show", format="json", hide="both", warn=True)
        if ret.exited != 0:
            return None
        return json.loads(ret.stdout)["token"]

    def create_deploy_token(self) -> str:
        self.tool.log("Creating deployment token")
        ret = self.tool.toolforge("components", "deploy-token", "create", format="json", hide="stdout")
        return json.loads(ret.stdout)["token"]

    def refresh_deploy_token(self) -> None:
        self.tool.toolforge("components", "deploy-token", "refresh", "--yes-im-sure", hide="both")
        self.tool.log("Rotated deployment token")

    def get_latest_deployment(self) -> dict[str, Any]:
        ret = self.tool.toolforge("components", "deployment", "show", format="json", hide="stdout")
        return json.loads(ret.stdout)

    def list_deployments(self) -> list[dict[str, Any]]:
        ret = self.tool.toolforge("components", "deployment", "list", format="json", hide="both", warn=True)
        if ret.exited != 0 and f"No deployments found for tool: {self.tool.name}" not in ret.stderr:
            raise RuntimeError(
                f"deployment list failed with {ret.exited}\nStdout:\n{ret.stdout}\nStderr: \n{ret.stderr}\n"
            )
        return json.loads(ret.stdout or "{}").get("data", {}).get("deployments", [])

    def delete_all_deployments(self) -> None:
        self.tool.log("Removing all deployments")
        for deployment in self.list_deployments():
            self.tool.toolforge(
                "components", "deployment", "delete", "--yes-im-sure", deployment["deploy_id"], hide="both"
            )

    def has_quota_failure(self, deployment: dict[str, Any]) -> bool:
        return any(
            self.tool.builds.failed_due_to_quota(build["build_id"])
            for build in deployment.get("builds", {}).values()
            if build["build_status"] == "failed"
        )

    def show_deployment(self, deploy_id: str) -> None:
        self.tool.toolforge("components", "deployment", "show", deploy_id)

    def start_deployment(self, deploy_token: str, force_run: bool, force_build: bool) -> str | None:
        r = session.post(
            self.api_url,
            params={
                "token": deploy_token,
                "force-run": force_run,
                "force-build": force_build,
            },
        )
        if r.status_code == 409:
            self.tool.log("Deployment already in progress - multiple/queueing not supported currently!")
            return None

        raise_for_status_with_no_url(r)
        return r.json()["data"]["deploy_id"]

    def get_deployment_status(self, deploy_token: str, deploy_id: str) -> str:
        r = session.get(f"{self.api_url}/{deploy_id}", params={"token": deploy_token})
        raise_for_status_with_no_url(r)
        return r.json()["data"].get("status", "pending")

    def wait_for_deployment(self, deploy_token: str, deploy_id: str) -> str:
        while (status := self.get_deployment_status(deploy_token, deploy_id)) in IN_PROGRESS_STATES:
            time.sleep(1)
        return status

    def deploy(self, force_run: bool = False, force_build: bool = False) -> bool:
        deploy_token = self.get_deploy_token() or self.create_deploy_token()
        if (deploy_id := self.start_deployment(deploy_token, force_run, force_build)) is None:
            return False

        self.tool.log(f"Started deployment: {deploy_id}")
        if (status := self.wait_for_deployment(deploy_token, deploy_id)) == "successful":
            self.tool.log("Deployment has finished successfully")
            return True

        self.tool.log(f"Deployment {deploy_id} is not pending, running or successful: {status}")
        if TARGET_TOOL:
            self.show_deployment(deploy_id)
        return False
