from backend.agents.state import AgentState
from backend.agents.sql_agent import sql_agent


async def sql_node(state: AgentState):

    result = await sql_agent.ask(state["question"])

    state["answer"] = result

    return state