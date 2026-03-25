from fastapi import APIRouter
from ..models import GeneratedTest, TraceLink
from typing import List, Dict

router = APIRouter(prefix="/traceability", tags=["traceability"])

@router.post("/matrix")
async def matrix(tests: List[GeneratedTest])->Dict[str, List[TraceLink]]:
    links = []
    for t in tests:
        links.append(TraceLink(from_id=t.requirement_id, to_id=t.id, type="REQ->TEST"))
    by_req = {}
    for l in links:
        by_req.setdefault(l.from_id, []).append(l)
    return by_req
