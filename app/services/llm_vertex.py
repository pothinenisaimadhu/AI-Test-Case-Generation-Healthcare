import json
from typing import List, Dict
from tenacity import retry, stop_after_attempt, wait_exponential
from ..config import settings

SYSTEM_PATH = "app/prompts/system_healthcare.txt"

def _load_system()->str:
    with open(SYSTEM_PATH, "r", encoding="utf-8") as f:
        return f.read().strip()

def _build_user_prompt(requirements:List[Dict], context:str|None)->str:
    schema_hint = {
        "tests":[{
            "id":"T-0001",
            "requirement_id":"REQ-0001",
            "title":"...",
            "steps":["..."],
            "expected_results":["..."],
            "data_sets":[{"field":"value"}],
            "risk_controls":["..."],
            "standard_refs":["IEC 62304","ISO 14971"],
            "priority":"P2"
        }]
    }
    return (
        f"Context:\n{context or 'N/A'}\n\n"
        f"Requirements JSON: {json.dumps(requirements, ensure_ascii=False)}\n\n"
        f"Return JSON strictly in this shape: {json.dumps(schema_hint, ensure_ascii=False)}"
    )

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
def generate_tests(requirements:List[Dict], context:str|None)->Dict:
    # Dry-run returns deterministic mock.
    if settings.VERTEX_DRY_RUN:
        tests = []
        for i, r in enumerate(requirements, start=1):
            tests.append({
                "id": f"T-{i:04d}",
                "requirement_id": r["id"],
                "title": f"Verify: {r['title'][:60]}",
                "steps": ["Step 1: Setup preconditions", "Step 2: Execute function", "Step 3: Validate output"],
                "expected_results": ["System behaves per requirement", "No errors logged"],
                "data_sets": [{"input":"sample","expected":"ok"}],
                "risk_controls": ["Audit trail present"],
                "standard_refs": ["IEC 62304","ISO 14971"],
                "priority": "P2",
                "trace": {"evidence":[]}
            })
        return {"tests": tests}
    # Real Vertex AI call
    from google.cloud import aiplatform
    aiplatform.init(project=settings.PROJECT_ID, location=settings.VERTEX_LOCATION)
    from vertexai.generative_models import GenerativeModel
    model = GenerativeModel(settings.VERTEX_MODEL)
    system = _load_system()
    prompt = _build_user_prompt(requirements, context)

    resp = model.generate_content(
        [{"role":"user","parts":[system + "\n\n" + prompt]}],
        generation_config={"temperature":0.2, "max_output_tokens": 2048},
    )
    text = resp.text
    return json.loads(text)
