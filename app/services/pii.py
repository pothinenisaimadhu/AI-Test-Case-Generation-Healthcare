import re

PII_PATTERNS = [
    (re.compile(r"[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}"), "[EMAIL]"),
    (re.compile(r"\b\d{3}[- ]?\d{2}[- ]?\d{4}\b"), "[SSN]"),
    (re.compile(r"\b\+?\d{7,15}\b"), "[PHONE]"),
]

def mask(text:str)->str:
    redacted = text
    for pat, repl in PII_PATTERNS:
        redacted = pat.sub(repl, redacted)
    return redacted
