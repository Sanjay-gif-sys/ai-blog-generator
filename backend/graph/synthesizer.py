def synthesizer(state):
    sections = state.get("completed_sections", [])

    final_blog = "\n\n---\n\n".join(sections)

    return {"final_report": final_blog}