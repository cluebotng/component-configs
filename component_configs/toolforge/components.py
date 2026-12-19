import time

import yaml

from component_configs.settings import REPO_DIR, TARGET_TOOL
from component_configs.toolforge.api import unwrap
from component_configs.toolforge.api_client.api.components import (
    components_create_tool_deployment,
    components_delete_tool_deploy_token,
    components_delete_tool_deployment,
    components_get_latest_deployment,
    components_get_tool_deploy_token,
    components_get_tool_deployment,
    components_list_tool_deployments,
    components_update_tool_config,
)
from component_configs.toolforge.api_client.models import (
    ApiResponseDeployment,
    ApiResponseDeploymentList,
    ApiResponseDeployToken,
    ApiResponseToolConfig,
    Deployment,
    DeploymentBuildState,
    DeploymentCreateRequest,
    DeploymentState,
    ToolConfig,
)
from component_configs.toolforge.base import ToolforgeComponent

IN_PROGRESS_STATES = [DeploymentState.PENDING, DeploymentState.RUNNING]


class Components(ToolforgeComponent):
    def update_config(self) -> None:
        self.tool.log("Applying component config")
        with (REPO_DIR / f"{self.tool.name}.yaml").open("r") as fh:
            config = ToolConfig.from_dict(yaml.safe_load(fh))
        unwrap(
            components_update_tool_config.sync_detailed(self.tool.name, client=self.tool.api, body=config),
            ApiResponseToolConfig,
        )

    def get_deploy_token(self) -> str | None:
        response = components_get_tool_deploy_token.sync_detailed(self.tool.name, client=self.tool.api)
        if response.status_code == 404:
            return None
        return str(unwrap(response, ApiResponseDeployToken).data.token)

    def delete_deploy_token(self) -> None:
        self.tool.log("Removing deployment token")
        unwrap(
            components_delete_tool_deploy_token.sync_detailed(self.tool.name, client=self.tool.api),
            ApiResponseDeployToken,
        )

    def get_deployment(self, deploy_id: str) -> Deployment:
        response = components_get_tool_deployment.sync_detailed(self.tool.name, deploy_id, client=self.tool.api)
        return unwrap(response, ApiResponseDeployment).data

    def get_latest_deployment(self) -> Deployment:
        response = components_get_latest_deployment.sync_detailed(self.tool.name, client=self.tool.api)
        return unwrap(response, ApiResponseDeployment).data

    def list_deployments(self) -> list[Deployment]:
        response = components_list_tool_deployments.sync_detailed(self.tool.name, client=self.tool.api)
        if response.status_code == 404:
            return []
        return unwrap(response, ApiResponseDeploymentList).data.deployments

    def delete_all_deployments(self) -> None:
        self.tool.log("Removing all deployments")
        for deployment in self.list_deployments():
            unwrap(
                components_delete_tool_deployment.sync_detailed(
                    self.tool.name, deployment.deploy_id, client=self.tool.api
                ),
                ApiResponseDeployment,
            )

    def has_quota_failure(self, deployment: Deployment) -> bool:
        return any(
            self.tool.builds.failed_due_to_quota(build.build_id)
            for build in deployment.builds.additional_properties.values()
            if build.build_status == DeploymentBuildState.FAILED
        )

    def show_deployment(self, deployment: Deployment) -> None:
        self.tool.log(f"Deployment {deployment.deploy_id}: {deployment.status} {deployment.long_status}")
        for name, build in deployment.builds.additional_properties.items():
            self.tool.log(f" build {name} ({build.build_id}): {build.build_status} {build.build_long_status}")
        for name, run in deployment.runs.additional_properties.items():
            self.tool.log(f" run {name}: {run.run_status} {run.run_long_status}")

    def start_deployment(self, force_run: bool, force_build: bool) -> str | None:
        response = components_create_tool_deployment.sync_detailed(
            self.tool.name,
            client=self.tool.api,
            body=DeploymentCreateRequest(),
            force_run=force_run,
            force_build=force_build,
        )
        if response.status_code == 409:
            self.tool.log("Deployment already in progress - multiple/queueing not supported currently!")
            return None
        return unwrap(response, ApiResponseDeployment).data.deploy_id

    def wait_for_deployment(self, deploy_id: str) -> Deployment:
        while (deployment := self.get_deployment(deploy_id)).status in IN_PROGRESS_STATES:
            time.sleep(1)
        return deployment

    def deploy(self, force_run: bool = False, force_build: bool = False) -> bool:
        if (deploy_id := self.start_deployment(force_run, force_build)) is None:
            return False

        self.tool.log(f"Started deployment: {deploy_id}")
        if (deployment := self.wait_for_deployment(deploy_id)).status == DeploymentState.SUCCESSFUL:
            self.tool.log("Deployment has finished successfully")
            return True

        self.tool.log(f"Deployment {deploy_id} is not pending, running or successful: {deployment.status}")
        if TARGET_TOOL:
            self.show_deployment(deployment)
        return False
