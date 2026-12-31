import os
import litellm

class LLMProxyGateway:
    """Routes agent requests through LiteLLM using tier-mapped profiles."""

    PROFILES = {
        "eco": {"orchestrator": "gpt-4o", "recon": "gpt-4o-mini"},
        "max": {"orchestrator": "claude-3-5-sonnet-20241022", "recon": "claude-3-5-sonnet-20241022"},
        "test": {"orchestrator": "gpt-4o-mini", "recon": "gpt-4o-mini"}
    }

    def __init__(self):
        self.proxy_url = os.getenv("DECEPTICON_LLM__PROXY_URL", "http://localhost:4000")
        self.profile = os.getenv("DECEPTICON_MODEL_PROFILE", "eco")

    def completion(self, agent_role: str, messages: list) -> str:
        model = self.PROFILES.get(self.profile, {}).get(agent_role, "gpt-4o-mini")
        response = litellm.completion(
            model=model,
            messages=messages,
            api_base=self.proxy_url
        )
        return response.choices[0].message.content
