from metaclasses.agents_metaclasses.agents_meta import AgentsMeta
from typing import List, Optional

class SAgent(metaclass = AgentsMeta):
    def __init__(self, name:str, instructions:str, model:str, handsoff:Optional[List[str]]=None, tools:Optional[List[str]]=None):
        self.name =name
        self.instructions =instructions
        self.model =model
        self.handsoff =handsoff
        self.tools =tools or []

