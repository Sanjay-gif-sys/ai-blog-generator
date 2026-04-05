from langchain_core.messages import SystemMessage, HumanMessage
from graph.llm import llm
from graph.state import WorkerState


def llm_call(state: WorkerState):
    """Worker writes a section of the Blog report"""

    # Generate section
    section = llm.invoke(
        [
            SystemMessage(
                content="Write a Blog report section following the provided name and description. Include no preamble for each section."
            ),
            HumanMessage(
                content=f"Here is the section name: {state['section'].name} and description: {state['section'].description}"
            ),
        ]
    )

    # Write the updated section to completed sections
    return {"completed_sections": [section.content]}
