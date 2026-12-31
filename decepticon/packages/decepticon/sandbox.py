import docker
import time
from typing import Dict, Any

class SandboxExecutor:
    """Runs commands inside persistent tmux sessions on sandbox-net."""

    def __init__(self, container_name: str = "decepticon-kali-sandbox"):
        self.client = docker.from_env()
        self.container_name = container_name

    def _get_container(self):
        return self.client.containers.get(self.container_name)

    def execute_in_tmux(self, session_name: str, command: str, timeout: int = 10) -> str:
        """Executes interactive commands inside tmux with prompt detection."""
        container = self._get_container()
        
        # Ensure tmux session exists
        check_session = container.exec_run(f"tmux has-session -t {session_name}")
        if check_session.exit_code != 0:
            container.exec_run(f"tmux new-session -d -s {session_name}")

        # Send command to tmux session
        container.exec_run(f"tmux send-keys -t {session_name} '{command}' C-m")
        time.sleep(2)  # Allow command execution

        # Capture pane buffer output
        result = container.exec_run(f"tmux capture-pane -pt {session_name}")
        return result.output.decode("utf-8", errors="replace")
