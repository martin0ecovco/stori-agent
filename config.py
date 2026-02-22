AGENT_MODELS = {
    "supervisor":   "openai:gpt-4o-mini",  # non-reasoning model — orchestrates subagents
    "csv_agent":    "openai:o4-mini",       # reasoning model — data retrieval & analysis
    "policy_agent": "openai:o4-mini",       # reasoning model — policy evaluation
}
