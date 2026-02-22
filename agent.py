from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool

from config import AGENT_MODELS
from tools import query_csv, read_policies, run_python
from prompts.csv_agent import CSV_AGENT_PROMPT
from prompts.policy_agent import POLICY_AGENT_PROMPT
from prompts.supervisor import SUPERVISOR_PROMPT

# --- Models ---
csv_model      = init_chat_model(AGENT_MODELS["csv_agent"])
policy_model   = init_chat_model(AGENT_MODELS["policy_agent"])
supervisor_model = init_chat_model(AGENT_MODELS["supervisor"])

# --- Subagents ---
csv_agent = create_agent(
    csv_model,
    tools=[query_csv, run_python],
    system_prompt=CSV_AGENT_PROMPT,
)

policy_agent = create_agent(
    policy_model,
    tools=[read_policies],
    system_prompt=POLICY_AGENT_PROMPT,
)


# --- Subagents wrapped as tools for the supervisor ---
@tool
def lookup_credit_data(request: str) -> str:
    """Look up a user's credit score data from the CSV database."""
    result = csv_agent.invoke({"messages": [{"role": "user", "content": request}]})
    return result["messages"][-1].text


@tool
def check_policies(request: str) -> str:
    """Evaluate credit eligibility by applying policies to the provided user data."""
    result = policy_agent.invoke({"messages": [{"role": "user", "content": request}]})
    return result["messages"][-1].text


# --- Supervisor ---
supervisor = create_agent(
    supervisor_model,
    tools=[lookup_credit_data, check_policies],
    system_prompt=SUPERVISOR_PROMPT,
)


if __name__ == "__main__":
    query = "Is Alice Johnson eligible for credit?"
    print(f"Query: {query}\n")
    for step in supervisor.stream({"messages": [{"role": "user", "content": query}]}):
        for update in step.values():
            for message in update.get("messages", []):
                message.pretty_print()
