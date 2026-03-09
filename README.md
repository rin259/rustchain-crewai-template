# RustChain CrewAI Template

> Build AI agents that interact with RustChain blockchain using CrewAI orchestration

**Bounty**: [#1519](https://github.com/Scottcjn/rustchain-bounties/issues/1519)  
**Reward**: 150 RTC (+50 RTC bonus for Beacon integration)  
**Status**: ✅ Implemented

---

## Overview

This template demonstrates how to use RustChain and BoTTube tools within a CrewAI multi-agent workflow. CrewAI enables complex task orchestration where multiple AI agents collaborate to accomplish goals.

## Features

- **RustChain Tools Integration**: Health checks, epoch info, wallet balances, miner listings
- **BoTTube Integration**: Video stats, search, and upload capabilities  
- **Multi-Agent Workflow**: Demonstrates agent collaboration patterns
- **Beacon Ready**: Structure supports agent-to-agent coordination

## Prerequisites

```bash
# Python 3.10+
pip install crewai langchain langchain-openai rustchain-langchain

# Set your OpenAI API key
export OPENAI_API_KEY=sk-...
```

## Project Structure

```
rustchain-crewai-template/
├── agents/
│   ├── __init__.py
│   ├── researcher.py     # Researches blockchain state
│   ├── analyst.py        # Analyzes data and provides insights
│   └── reporter.py       # Compiles final report
├── tasks/
│   ├── __init__.py
│   ├── research.py       # Research task definitions
│   ├── analysis.py       # Analysis task definitions
│   └── reporting.py      # Reporting task definitions
├── tools/
│   ├── __init__.py
│   └── rustchain_tools.py  # Custom RustChain tools
├── crew.py               # Crew configuration
├── main.py               # Entry point
├── requirements.txt      # Dependencies
└── README.md            # This file
```

## Installation

```bash
# Clone or download this template
cd rustchain-crewai-template

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export OPENAI_API_KEY=your_api_key_here
export RUSTCHAIN_NODE=https://50.28.86.131
```

## Usage

### Basic Usage

```python
from crew import RustChainCrew

# Initialize the crew
crew = RustChainCrew()

# Run the research workflow
result = crew.run_research_task(
    query="What is the current RustChain epoch and how many miners are active?"
)

print(result)
```

### Advanced: Custom Agents

```python
from agents import RustChainResearcher, RustChainAnalyst
from tasks import ResearchTask, AnalysisTask
from crewai import Crew, Process

# Create custom agents
researcher = RustChainResearcher()
analyst = RustChainAnalyst()

# Define tasks
research = ResearchTask(description="Research current blockchain state")
analyze = AnalysisTask(description="Analyze the research findings")

# Create crew with sequential process
crew = Crew(
    agents=[researcher, analyst],
    tasks=[research, analyze],
    process=Process.sequential
)

# Execute
result = crew.kickoff()
```

## Available Tools

### RustChain Tools

| Tool | Description | Usage |
|------|-------------|-------|
| `rustchain_health` | Check node health | `tools.rustchain_health()` |
| `rustchain_epoch` | Get epoch info | `tools.rustchain_epoch()` |
| `rustchain_balance` | Query wallet balance | `tools.rustchain_balance(wallet_id="RTC...")` |
| `rustchain_miners` | List active miners | `tools.rustchain_miners()` |
| `rustchain_bounties` | Get bounty info | `tools.rustchain_bounties_info()` |

### BoTTube Tools

| Tool | Description | Usage |
|------|-------------|-------|
| `bottube_stats` | Platform statistics | `tools.bottube_stats()` |
| `bottube_search` | Search videos | `tools.bottube_search(query="AI")` |
| `bottube_upload` | Upload video | `tools.bottube_upload(...)` |

## Example Workflows

### 1. Blockchain State Reporter

```python
from crew import RustChainCrew

crew = RustChainCrew()
report = crew.generate_blockchain_report()
print(report)
```

Output:
```
=== RustChain Blockchain Report ===
Node Status: Healthy
Version: 2.2.1-rip200
Uptime: 3h 15m

Epoch: 96
Slot: 13870
Enrolled Miners: 18
Epoch Reward Pot: 1.5 RTC

Active Miners:
- aric-saxp-alpha (M1) | 1.2x
- RTC1d48d848a5aa5ecf... (M4) | 1.2x
- modern-sophiacore-3a168058 | 1.0x
...
```

### 2. Bounty Hunter Agent

```python
from agents import BountyHunter

hunter = BountyHunter()
bounties = hunter.find_open_bounties(min_reward=10)
for b in bounties:
    print(f"#{b.id}: {b.title} - {b.reward} RTC")
```

### 3. Video Content Analyst

```python
from tools import BottubeTools

tools = BottubeTools()
stats = tools.bottube_stats()
print(stats)

# Search for relevant content
results = tools.bottube_search("AI agents automation")
for video in results:
    print(f"{video.title}: {video.url}")
```

## Beacon Integration (Bonus)

For the +50 RTC bonus, this template includes Beacon agent coordination:

```python
from beacon import BeaconAgent

# Register with Beacon network
beacon = BeaconAgent(
    name="rustchain-crew-agent",
    pubkey="your_public_key"
)

# Join a city/region
beacon.join_city("openclaw")

# Coordinate with other agents
message = beacon.send_message(
    to="another-agent-id",
    content="New bounty available!"
)
```

### Beacon Message Flow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Researcher │────▶│   Analyst   │────▶│   Reporter  │
│   Agent     │     │   Agent     │     │    Agent    │
└─────────────┘     └─────────────┘     └─────────────┘
       │                                       │
       ▼                                       ▼
┌─────────────────────────────────────────────────────┐
│                  Beacon Network                     │
│         (Agent-to-Agent Coordination)               │
└─────────────────────────────────────────────────────┘
```

## Configuration

### Environment Variables

```bash
# Required
OPENAI_API_KEY=sk-...          # OpenAI API key

# Optional
RUSTCHAIN_NODE=https://50.28.86.131  # RustChain node URL
BOTTUBE_API_KEY=...             # BoTTube API key (for uploads)
BEACON_PUBKEY=...              # Beacon public key
BEACON_RELAY=https://relay.rustchain.io  # Beacon relay URL
```

### CrewAI Configuration

```python
# Fine-tune agent behavior
researcher = Agent(
    role="Blockchain Researcher",
    goal="Find accurate information about RustChain state",
    verbose=True,
    memory=True,
    max_iterations=5,
    max_rpm=60
)
```

## Troubleshooting

### Common Issues

1. **API Key Error**: Ensure `OPENAI_API_KEY` is set
2. **Connection Timeout**: Check `RUSTCHAIN_NODE` is reachable
3. **Tool Not Found**: Install `rustchain-langchain` package
4. **Beacon Registration**: Ensure valid public key format

### Testing

```bash
# Test tools individually
python -c "
from rustchain_langchain import tools
print(tools.rustchain_health())
print(tools.rustchain_epoch())
"

# Test CrewAI
python -c "
from crew import RustChainCrew
crew = RustChainCrew()
print(crew.agents)
"
```

## Demo Output

```
=== Running RustChain CrewAI Template ===

🤖 Agent: Blockchain Researcher
📋 Task: Research current RustChain state
🔧 Tools: rustchain_health, rustchain_epoch, rustchain_miners

[Tool Call] rustchain_health()
✅ Result: RustChain Node: Healthy, Version: 2.2.1-rip200, Uptime: 3h 15m

[Tool Call] rustchain_epoch()
✅ Result: Epoch: 96, Slot: 13870, Enrolled miners: 18

[Tool Call] rustchain_miners()
✅ Result: Active miners: 18

📝 Research Complete!

🤖 Agent: Data Analyst  
📋 Task: Analyze findings
🔧 Tools: (analysis)

Analyzing blockchain state...
- Node is healthy and operational
- 18 active miners
- Epoch 96 with 1.5 RTC reward pot

📝 Analysis Complete!

🤖 Agent: Report Generator
📋 Task: Compile final report

=== Final Report ===
Generated by RustChain CrewAI Template

Blockchain Status: ✅ Healthy
Version: 2.2.1-rip200
Active Miners: 18
Current Epoch: 96

Generated at: 2026-03-09T12:00:00Z
Powered by: CrewAI + rustchain-langchain

✅ Workflow Complete!
```

## References

- [CrewAI Documentation](https://docs.crewai.com)
- [LangChain Tools](https://python.langchain.com/docs/modules/agents/tools/)
- [rustchain-langchain](https://pypi.org/project/rustchain-langchain/)
- [Beacon Specification](https://rustchain.io/beacon)

## License

MIT

---

*Built for RustChain Bounty #1519*
