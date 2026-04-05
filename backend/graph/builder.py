from langgraph.graph import StateGraph, START, END
from graph.state import State
from graph.orchestrator import orchestrator
from graph.worker import llm_call
from graph.synthesizer import synthesizer
from langgraph.constants import Send


# Conditional edge to call worker node dynamically
def assign_workers(state : State):
    """ Assign a worker to each section in the plan"""
    
    return [Send("llm_call",{"section":s}) for s in state["sections"]]


def build_graph():
    builder = StateGraph(State)
    
    builder.add_node("orchestrator", orchestrator)
    builder.add_node("llm_call", llm_call)
    builder.add_node("synthesizer", synthesizer)

    builder.add_edge(START, "orchestrator")

    builder.add_conditional_edges(
        "orchestrator",
        assign_workers,
        ["llm_call"]
    )

    builder.add_edge("llm_call", "synthesizer")
    builder.add_edge("synthesizer", END)

    return builder.compile()