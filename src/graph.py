from langgraph.graph import StateGraph, END

from state import AgentState

from agents import (
    router,
    knowledge_agent,
    summary_agent,
    math_agent
)

builder = StateGraph(AgentState)

builder.add_node("router", router)

builder.add_node(
    "knowledge_agent",
    knowledge_agent
)

builder.add_node(
    "summary_agent",
    summary_agent
)

builder.add_node(
    "math_agent",
    math_agent
)


builder.set_entry_point("router")


def route_decision(state):

    return state["route"]


builder.add_conditional_edges(
    "router",
    route_decision,
    {
        "knowledge": "knowledge_agent",
        "summary": "summary_agent",
        "math": "math_agent"
    }
)


builder.add_edge(
    "knowledge_agent",
    END
)

builder.add_edge(
    "summary_agent",
    END
)

builder.add_edge(
    "math_agent",
    END
)

graph = builder.compile()