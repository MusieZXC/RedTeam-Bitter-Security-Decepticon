# Decepticon — Autonomous Red Team Agent



> Reconstructed Autonomous Red Team Framework built for adversary simulation, multi-agent kill-chain orchestration, and hardened dual-network isolation.



## Key Features



- **16 Specialist Agent Roster**: Organized by attack phase (Recon, Exploitation, Post-Exploitation, AD, Cloud, Reversing) keeping fresh context windows per objective.

- **Interactive Shell Management**: Native handling of interactive CLI tools (`msfconsole`, `sliver-client`, `evil-winrm`) via persistent background `tmux` sessions.

- **Hardened Dual-Network Isolation**: Segregates management (`decepticon-net`) from execution (`sandbox-net`), linked via a dual-homed Neo4j attack graph.

- **Benchmark Proven**: Reaches **98.08% overall pass rate** across XBOW validation benchmarks (100% Level 1, 98.0% Level 2, 87.5% Level 3).



## Architecture Blueprint



```text

&#x20; [ Management Plane: decepticon-net ]

&#x20; ┌─────────────┐     ┌──────────────┐     ┌───────────────────┐

&#x20; │  LiteLLM    │ ──> │  PostgreSQL  │ ──> │ LangGraph Runtime │

&#x20; └─────────────┘     └──────────────┘     └───────────────────┘

&#x20;                                                    │

&#x20;                                          [ Dual-Homed Neo4j Graph ]

&#x20;                                                    │

&#x20; ┌──────────────────────────────────────────────────┴───────────────────┐

&#x20; │ [ Execution Plane: sandbox-net ]                                     │

&#x20; │  ┌─────────────────────────┐         ┌────────────────────────────┐  │

&#x20; │  │ Kali Sandbox (tmux)     │  <───>  │ Dynamic Specialist Pods    │  │

&#x20; │  └─────────────────────────┘         └────────────────────────────┘  │

&#x20; └──────────────────────────────────────────────────────────────────────┘

