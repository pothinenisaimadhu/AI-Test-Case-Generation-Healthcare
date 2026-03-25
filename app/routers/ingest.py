from fastapi import APIRouter, UploadFile, Form
from ..services.parsers import from_pdf, from_docx, from_xml, extract_requirements
from ..services.pii import mask
from ..services.compliance import tag_requirements
from ..models import Requirement
from typing import List

router = APIRouter(prefix="/ingest", tags=["ingest"])

@router.post("/upload", response_model=List[Requirement])
async def upload(file: UploadFile, pii_masking: bool = Form(default=True)):
    if file.filename.lower().endswith(".pdf"):
        text = from_pdf(file.file)
    elif file.filename.lower().endswith((".docx",".doc")):
        text = from_docx(file.file)
    elif file.filename.lower().endswith(".xml"):
        text = from_xml(file.file)
    else:
        text = (await file.read()).decode("utf-8", errors="ignore")

    if pii_masking:
        text = mask(text)

    reqs = extract_requirements(text)
    out = []
    for r in reqs:
        r["source"] = file.filename
        r["regulation_tags"] = tag_requirements(r["text"])
        out.append(Requirement(**r))
    return out
