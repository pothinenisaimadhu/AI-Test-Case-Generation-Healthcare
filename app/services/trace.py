from typing import List, Dict
from ..models import GeneratedTest, TraceLink

def build_traceability(tests:List[GeneratedTest])->List[TraceLink]:
    links: List[TraceLink] = []
    for t in tests:
        links.append(TraceLink(from_id=t.requirement_id, to_id=t.id, type="REQUIREMENT->TEST"))
        for ev in t.trace.get("evidence", []):
            links.append(TraceLink(from_id=t.id, to_id=ev, type="TEST->EVIDENCE"))
    return links
