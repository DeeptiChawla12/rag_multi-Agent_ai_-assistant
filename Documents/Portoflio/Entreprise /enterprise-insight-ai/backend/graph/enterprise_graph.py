from langgraph.graph import StateGraph, END

from backend.agents.state import AgentState
from backend.agents.supervisor import supervisor
from backend.agents.sql_node import sql_node
from backend.agents.rag_node import rag_node


builder = StateGraph(AgentState)

builder.add_node("supervisor", supervisor)
builder.add_node("sql", sql_node)
builder.add_node("rag", rag_node)

builder.set_entry_point("supervisor")


def route(state):

    return state["agent"]


builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sql": "sql",
        "rag": "rag",
    },
)

builder.add_edge("sql", END)
builder.add_edge("rag", END)

enterprise_graph = builder.compile()