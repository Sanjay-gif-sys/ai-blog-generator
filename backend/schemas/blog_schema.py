from pydantic import BaseModel, Field
from typing import List

class Section(BaseModel):
    name : str = Field(description="Name for the section of the Blog Report")
    description: str = Field(description="Breif overview of the main topics and concepts of the section")
    
class Sections(BaseModel):
    sections : List[Section] = Field(description="Sections of the Blog Report")