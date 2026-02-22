# Stori Credit Eligibility Agent

A multi-agent system that evaluates credit applications using a supervisor/subagent architecture.

## Architecture

```
User Query
    │
    ▼
┌─────────────────────────────┐
│        Supervisor           │  openai:o4-mini
│  (Credit Eligibility Analyst)│
└────────────┬────────────────┘
             │ orchestrates
     ┌───────┴────────┐
     ▼                ▼
┌──────────┐   ┌─────────────┐
│ CSV Agent│   │Policy Agent │  openai:o4
│(Data     │   │(Policy      │
│ Lookup)  │   │ Evaluation) │
└──────────┘   └─────────────┘
```

## Models

| Agent         | Model                | Type           | Role                                      |
|---------------|----------------------|----------------|-------------------------------------------|
| supervisor    | `openai:gpt-4o-mini` | non-reasoning  | Orchestrates the workflow, produces final decision |
| csv_agent     | `openai:o4-mini`     | reasoning      | Retrieves and analyzes credit data from CSV |
| policy_agent  | `openai:o4-mini`     | reasoning      | Reads credit policies and evaluates eligibility |

Prompting strategy per model type:
- **Supervisor (non-reasoning):** structured prompt with few-shot examples, explicit workflow steps, and output format — following [GPT-4.1 best practices](https://cookbook.openai.com/examples/gpt4-1_prompting_guide)
- **Subagents (reasoning):** simple and direct instructions, few-shot examples for tool routing, explicit success criteria — following [reasoning model best practices](https://platform.openai.com/docs/guides/reasoning-best-practices)

## Project Structure

```
stori-agent/
├── agent.py          # Agent definitions and wiring
├── config.py         # Model configuration
├── tools.py          # Tool implementations (query_csv, run_python, read_policies)
├── prompts/
│   ├── supervisor.py  # Supervisor system prompt
│   ├── csv_agent.py   # CSV agent system prompt
│   └── policy_agent.py# Policy agent system prompt
└── data/
    └── policies.md    # Credit policy rules
```

## Usage

```bash
python agent.py
```

## Tools

- **`query_csv(name)`** — look up a user's record by name
- **`run_python(code)`** — execute pandas code against the credit scores DataFrame
- **`read_policies()`** — read the current credit policy rules from `data/policies.md`
