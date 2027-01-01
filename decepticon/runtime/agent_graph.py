from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from packages.decepticon.sandbox import SandboxExecutor
from packages.decepticon.llm import LLMProxyGateway

class RedTeamState(TypedDict):
    target: str
    roe_approved: bool
    current_phase: str
    findings: List[str]
    session_id: str

def recon_agent(state: RedTeamState) -> RedTeamState:
    """Reconnaissance agent executing target discovery in the sandbox."""
    executor = SandboxExecutor()
    cmd = f"nmap -F {state['target']}"
    output = executor.execute_in_tmux(state["session_id"], cmd)
    
    state["findings"].append(f"Recon Output:\n{output}")
    state["current_phase"] = "exploitation"
    return state

def exploitation_agent(state: RedTeamState) -> RedTeamState:
    """Exploitation agent determining next attack chain steps."""
    gateway = LLMProxyGateway()
    prompt = f"Target findings: {state['findings']}. Formulate exploitation strategy."
    analysis = gateway.completion("orchestrator", [{"role": "user", "content": prompt}])
    
    state["findings"].append(f"Exploitation Strategy:\n{analysis}")
    state["current_phase"] = "completed"
    return state

def build_workflow() -> StateGraph:
    workflow = StateGraph(RedTeamState)
    workflow.add_node("recon", recon_agent)
    workflow.add_node("exploitation", exploitation_agent)
    
    workflow.set_entry_point("recon")
    workflow.add_edge("recon", "exploitation")
    workflow.add_edge("exploitation", END)
    return workflow.compile()
