from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class Requirement(BaseModel):
    id: str
    title: str
    text: str
    source: str = "upload"
    regulation_tags: List[str] = Field(default_factory=list)
    risk_level: Optional[str] = None  # Low/Medium/High

class GeneratedTest(BaseModel):
    id: str
    requirement_id: str
    title: str
    steps: List[str]
    expected_results: List[str]
    data_sets: List[Dict[str, Any]] = Field(default_factory=list)
    risk_controls: List[str] = Field(default_factory=list)
    standard_refs: List[str] = Field(default_factory=list)
    priority: Optional[str] = "P2"
    trace: Dict[str, Any] = Field(default_factory=dict)  # { "design":[], "code":[], "evidence":[] }

class TraceLink(BaseModel):
    from_id: str
    to_id: str
    type: str  # REQUIREMENT->TEST, TEST->EVIDENCE, etc.

class GenerateRequest(BaseModel):
    requirements: List[Requirement]
    context: Optional[str] = None
    toolchain_sync: bool = False
    dry_run: Optional[bool] = None

class GenerateResponse(BaseModel):
    tests: List[GeneratedTest]
    links: List[TraceLink]
    compliance_summary: Dict[str, Any]
