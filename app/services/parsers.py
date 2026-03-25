from typing import List
from pypdf import PdfReader
from docx import Document as DocxDocument
from lxml import etree

def from_pdf(path:str)->str:
    text = []
    reader = PdfReader(path)
    for page in reader.pages:
        text.append(page.extract_text() or "")
    return "\n".join(text).strip()

def from_docx(path:str)->str:
    d = DocxDocument(path)
    return "\n".join(p.text for p in d.paragraphs).strip()

def from_xml(path:str)->str:
    tree = etree.parse(path)
    return " ".join(tree.xpath("string(//*)").split())

def extract_requirements(raw_text:str)->List[dict]:
    # Naive example: split on "REQ-" ids or bullet-style. Replace with NLP as needed.
    lines = [l.strip() for l in raw_text.splitlines() if l.strip()]
    reqs, buf, idx = [], [], 1
    for ln in lines:
        if ln.lower().startswith(("req-", "requirement")) and buf:
            reqs.append({"id": f"REQ-{idx:04d}", "title": buf[0][:80], "text": "\n".join(buf)})
            buf, idx = [ln], idx+1
        else:
            buf.append(ln)
    if buf:
        reqs.append({"id": f"REQ-{idx:04d}", "title": buf[0][:80], "text": "\n".join(buf)})
    return reqs
