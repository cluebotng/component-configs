import json
import os
import subprocess
import sys
import tempfile
from pathlib import PosixPath
from typing import Any

import httpx2

from component_configs.settings import REPO_DIR, TOOLFORGE_OPENAPI_URL, USER_AGENT


def _clean_data_types(node: Any) -> Any:
    if isinstance(node, list):
        return [_clean_data_types(item) for item in node]

    if not isinstance(node, dict):
        return node

    node = {key: _clean_data_types(value) for key, value in node.items()}

    for key in ("anyOf", "oneOf"):
        if {"type": "string"} in node.get(key, []):
            node[key] = [option for option in node[key] if not ("const" in option and option.get("type") == "string")]
    return node


def generate_api_client() -> None:
    r = httpx2.get(TOOLFORGE_OPENAPI_URL, headers={"User-Agent": USER_AGENT})
    r.raise_for_status()
    spec = r.json()

    with tempfile.TemporaryDirectory() as tmp_dir:
        spec_path = PosixPath(tmp_dir) / "openapi.json"
        spec_path.write_text(json.dumps(_clean_data_types(spec)))
        subprocess.run(
            [
                sys.executable,
                "-m",
                "openapi_python_client",
                "generate",
                "--path",
                str(spec_path),
                "--meta",
                "none",
                "--output-path",
                str(REPO_DIR / "component_configs" / "toolforge" / "api_client"),
                "--overwrite",
            ],
            check=True,
            env=os.environ | {"PATH": f"{PosixPath(sys.executable).parent}{os.pathsep}{os.environ['PATH']}"},
        )
