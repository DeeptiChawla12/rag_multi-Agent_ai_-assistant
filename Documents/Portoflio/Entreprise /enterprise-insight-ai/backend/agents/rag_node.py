from backend.agents.state import AgentState


async def rag_node(state: AgentState):

    state["answer"] = "RAG Agent coming soon."

    return state