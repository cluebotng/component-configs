import os
from pathlib import PosixPath

TARGET_USER = os.environ.get("TARGET_USER")
TOOL_BASE_DIR = PosixPath("/data/project")
EMIT_LOG_MESSAGES = os.environ.get("EMIT_LOG_MESSAGES", "true") == "true"
REPO_DIR = PosixPath(__file__).parent.parent
TOOLFORGE_SSH_HOST = "login.toolforge.org"
