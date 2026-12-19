import os
from pathlib import PosixPath

TARGET_TOOL = os.environ.get("TARGET_TOOL")
TOOL_BASE_DIR = PosixPath("/data/project")
EMIT_LOG_MESSAGES = os.environ.get("EMIT_LOG_MESSAGES", "true") == "true"
REPO_DIR = PosixPath(__file__).parent.parent
TOOLFORGE_SSH_HOST = "login.toolforge.org"
USER_AGENT = "cluebotng/component-configs"
TOOLFORGE_PUBLIC_API_URL = "https://api.svc.toolforge.org"
TOOLFORGE_OPENAPI_URL = f"{TOOLFORGE_PUBLIC_API_URL}/openapi.json"
TOOLFORGE_API_URL = os.environ.get("TOOLFORGE_API_URL", "https://api.svc.tools.eqiad1.wikimedia.cloud:30003")
TOOLFORGE_API_SSH_TUNNEL = os.environ.get("TOOLFORGE_API_SSH_TUNNEL", "true") == "true"
