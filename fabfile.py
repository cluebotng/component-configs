from fabric import task

from component_configs.helpers.github import write_workflow
from component_configs.helpers.internal import check_task_result, get_selected_tools, get_static_files, get_target_tools
from component_configs.helpers.kubernetes import get_network_policies
from component_configs.helpers.openapi import generate_api_client
from component_configs.toolforge.api_client.models import DeploymentState


@task()
def update_network_policies(_ctx):
    """Execute a network policy deployment for a tool account."""
    network_policies = get_network_policies()
    for tool in get_selected_tools():
        is_success = True
        for network_policy in network_policies.get(tool.name, []):
            is_success &= tool.kubernetes.ensure(network_policy)
        check_task_result(tool, is_success)


@task()
def update_component_config(_ctx):
    """Ensure the tool accounts have a component config setup."""
    for tool in get_selected_tools():
        tool.components.update_config()


@task()
def execute_deployment(_ctx, force_run: bool = False, force_build: bool = False):
    """Execute a component deployment for a tool account."""
    for tool in get_selected_tools():
        check_task_result(tool, tool.components.deploy(force_run, force_build))


@task()
def update_static_files(_ctx):
    """Execute a static file deployment for a tool account."""
    static_files = get_static_files(get_target_tools())
    for tool in get_selected_tools():
        is_success = True
        for static_file in static_files.get(tool.name, []):
            is_success &= tool.files.ensure(static_file)
        check_task_result(tool, is_success)


@task()
def dologmsg(_ctx, message):
    """Log a message to the Toolforge SAL for a tool account."""
    for tool in get_selected_tools(required_specific_tool=True):
        tool.dologmsg(message)


@task()
def create_workflows(_ctx):
    """Generate Github workflows for each tool."""
    for tool in get_selected_tools():
        write_workflow(tool)


@task()
def update_api_client(_ctx):
    """Regenerate the Toolforge API client from the OpenAPI spec."""
    generate_api_client()


@task()
def deploy(ctx):
    """Execute a full deployment for a tool account."""
    update_network_policies(ctx)
    update_component_config(ctx)
    execute_deployment(ctx)
    update_static_files(ctx)


@task()
def print_tools(_ctx):
    """Output a list of all tools managed by component-configs."""
    for tool_name in get_target_tools():
        print(tool_name)


@task()
def fix_build_quota(_ctx):
    """Fix deployment quota issues for a tool account."""
    for tool in get_selected_tools():
        deployment = tool.components.get_latest_deployment()
        if deployment.status != DeploymentState.FAILED:
            tool.log(f"Latest deployment did not fail ({deployment.status})")
            continue

        if not tool.components.has_quota_failure(deployment):
            tool.log("No quota issue detected")
            continue

        tool.log("Found quota issue in build failures")
        tool.builds.purge()
        check_task_result(tool, tool.components.deploy())


@task()
def restart_jobs(_ctx):
    """Restart all jobs associated with a tool."""
    for tool in get_selected_tools():
        for job in tool.jobs.get_continuous_jobs():
            tool.jobs.restart_job(job)


@task()
def set_envvar(_ctx, name, value):
    """Set an environment variable in the tool account."""
    for tool in get_selected_tools():
        tool.envvars.create(name, value)


@task()
def remove_deploy_token(_ctx):
    """Remove the deployment token from the tool account."""
    for tool in get_selected_tools():
        if tool.components.get_deploy_token():
            tool.components.delete_deploy_token()


@task()
def purge_tool_account(_ctx):
    """Remove all configuration from a tool account."""
    for tool in get_selected_tools(required_specific_tool=True):
        tool.jobs.flush()
        tool.builds.purge()
        tool.components.delete_all_deployments()
        tool.kubernetes.purge()
