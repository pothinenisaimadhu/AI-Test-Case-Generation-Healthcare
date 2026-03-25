from fastapi import APIRouter
from ..models import GenerateRequest, GenerateResponse, GeneratedTest
from ..services.llm_vertex import generate_tests
from ..services.trace import build_traceability
from ..services.compliance import standards_for_test
from ..services.storage import bigquery as bq
from ..config import settings

router = APIRouter(prefix="/generate", tags=["generate"])

@router.post("", response_model=GenerateResponse)
async def generate(req: GenerateRequest):
    # 1) Call LLM (Vertex / Dry-run)
    payload = [r.model_dump() for r in req.requirements]
    raw = generate_tests(payload, req.context)
    tests = [GeneratedTest(**t) for t in raw["tests"]]

    # 2) Add compliance refs from requirement tags
    for t in tests:
        r = next(r for r in req.requirements if r.id == t.requirement_id)
        t.standard_refs = standards_for_test(r.regulation_tags)

    # 3) Build traceability links
    links = build_traceability(tests)

    # 4) Persist to BigQuery
    try:
        bq.ensure_tables()
        bq.insert_rows(settings.BQ_TABLE_REQUIREMENTS, [r.model_dump() for r in req.requirements])
        bq.insert_rows(settings.BQ_TABLE_TESTS, [t.model_dump() for t in tests])
        bq.insert_rows(settings.BQ_TABLE_LINKS, [l.model_dump() for l in links])
    except Exception as e:
        # Log only; continue
        print("BigQuery persistence skipped or failed:", e)

    # 5) Optionally sync with toolchains (stubs handled in /integrations)
    return GenerateResponse(
        tests=tests,
        links=links,
        compliance_summary={"standards":["IEC 62304","ISO 14971","FDA 21 CFR Part 11"]},
    )
