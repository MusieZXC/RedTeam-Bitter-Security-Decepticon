import re
from typing import Dict, Optional

class InteractivePromptDetector:
    """Detects interactive shell prompts (msfconsole, sliver-client, evil-winrm) inside tmux."""

    PROMPT_PATTERNS = {
        "metasploit": r"msf\d?\s*([a-zA-Z0-9_\\(\\)\/-]+)?\s*>\s*$",
        "meterpreter": r"meterpreter\s*>\s*$",
        "sliver": r"sliver\s*(\\([a-zA-Z0-9_-]+\\))?\s*>\s*$",
        "evil_winrm": r"\*RBAC\*|\*EVIL-WINRM\*\s*>\s*$",
        "bash_shell": r"[a-zA-Z0-9_.-]+@[a-zA-Z0-9_.-]+:[~a-zA-Z0-9_\/-]+[\$#]\s*$"
    }

    @classmethod
    def detect_prompt(cls, pane_output: str) -> Optional[str]:
        """Parses the tail end of a tmux capture-pane output for active prompts."""
        lines = [line.strip() for line in pane_output.strip().split("\n") if line.strip()]
        if not lines:
            return None

        last_line = lines[-1]
        for tool_name, pattern in cls.PROMPT_PATTERNS.items():
            if re.search(pattern, last_line):
                return tool_name
        return None

    @classmethod
    def format_interactive_command(cls, tool_type: str, raw_command: str) -> str:
        """Ensures commands sent to interactive prompts are correctly terminated."""
        clean_cmd = raw_command.rstrip("\n")
        return f"{clean_cmd}"
