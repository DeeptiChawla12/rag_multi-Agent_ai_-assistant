from backend.agents.state import AgentState


async def supervisor(state: AgentState):

    question = state["question"].lower()

    sql_keywords = [
        "sales",
        "revenue",
        "customer",
        "database",
        "sql",
        "profit",
        "month",
        "city",
        "employee"
    ]

    if any(word in question for word in sql_keywords):
        state["agent"] = "sql"
    else:
        state["agent"] = "rag"

    return state