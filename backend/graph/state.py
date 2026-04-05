from typing import List, TypedDict, Annotated
import operator
from schemas.blog_schema import Section,Sections

class State(TypedDict):
    topic : str
    sections : list[Sections]
    completed_sections: Annotated[list, operator.add]
    final_report: str
    
# Worker state
class WorkerState(TypedDict):
    section : Section
    completed_sections : Annotated[list,operator.add]