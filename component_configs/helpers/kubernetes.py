from component_configs.helpers.internal import load_config_dir
from component_configs.kubernetes import NetworkPolicy


def get_network_policies() -> dict[str, list[NetworkPolicy]]:
    return {
        tool_name: [NetworkPolicy.from_values(entry) for entry in entries]
        for tool_name, entries in load_config_dir("network-policies").items()
    }
