from fastapi.testclient import TestClient
from app.main import app
from app.models import Requirement, GenerateRequest

client = TestClient(app)

def test_generate_dryrun():
    reqs = [Requirement(id="REQ-0001", title="System shall log audit events", text="Requirement text", regulation_tags=["FDA_PART11:audit_trail"])]
    body = GenerateRequest(requirements=reqs).model_dump(mode="json")
    r = client.post("/generate", json=body)
    assert r.status_code == 200
    data = r.json()
    assert data["tests"]
    assert data["links"]
