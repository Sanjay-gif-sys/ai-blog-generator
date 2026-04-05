from langchain_core.messages import SystemMessage, HumanMessage
from schemas.blog_schema import Sections
from graph.llm import llm  # your LLM setup
from graph.state import State, WorkerState


def orchestrator(state: State):
    
    planner = llm.with_structured_output(Sections)
    """Orchestrator that generates a plan for the Blog Report"""
    # Generate sections
    report_sections = planner.invoke(
        [
            SystemMessage(content="Generate a plan for the Blog report."),
            HumanMessage(content=f"Here is the report topic: {state['topic']}"),
        ]
    )

    ## print("Report Sections:", report_sections)

    return {"sections": report_sections.sections}
