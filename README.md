# AI Test Case Generator (Healthcare) — Vertex AI + FastAPI

An opinionated reference implementation for automating compliant, traceable test case generation from healthcare software requirements.  
Tech stack: **FastAPI**, **Vertex AI / Gemini**, **BigQuery**, **Firebase**, **Agent Builder (optional)**, **Jira / Azure DevOps / Polarion** connectors.

## Quick start

1. **Setup Google Cloud**: Authenticate (`gcloud auth application-default login`) and set `GOOGLE_CLOUD_PROJECT`.
2. **Install deps**: `pip install -r requirements.txt`
3. **Set env** (see `.env.example`): `export PROJECT_ID=...` etc.
4. **Run API**: `uvicorn app.main:app --reload`
5. **Open docs**: http://127.0.0.1:8000/docs

## What it does

- Ingests requirements (PDF/Word/XML/Markdown).
- Parses and normalizes into a unified schema.
- Calls **Gemini** to draft test cases + datasets using a compliance-aware prompt.
- Builds a **traceability matrix** (Req ⇄ Test ⇄ Risk ⇄ Evidence).
- Pushes artifacts to **BigQuery** for analytics.
- Syncs with **Jira / Azure DevOps / Polarion** (create/update Test cases, link Requirements).
- Enforces **GDPR** guardrails (PII masking, retention).
- Auth via **Firebase** (ID tokens) (optional).

> All cloud calls are wrapped; you can run locally with **dry-run** mode.

## Repo map

```
app/
  main.py
  config.py
  models.py
  routers/
    ingest.py
    generate.py
    traceability.py
    integrations.py
  services/
    llm_vertex.py
    parsers.py
    compliance.py
    trace.py
    pii.py
    toolchains/
      jira.py
      azure_devops.py
      polarion.py
    storage/
      bigquery.py
      secrets.py
  prompts/
    system_healthcare.txt
    testcase_template.md
  auth/
    firebase.py
firebase/
  firestore.rules
  storage.rules
tests/
  test_smoke.py
.env.example
Dockerfile
```

## Notes

- The Gemini prompt is tuned for **IEC 62304 / ISO 13485** traceability.
- Replace stubbed integration tokens with **Secret Manager** keys in production.
- See `/docs` for live API, including a demo `curl` in each endpoint.
