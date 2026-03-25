from typing import List, Dict

IEC_62304 = {
    "unit_testing": "Software unit verification",
    "integration_testing": "Software integration testing",
    "system_testing": "Software system testing",
}
FDA_PART11 = {
    "audit_trail": "Records / Audit Trails",
    "e_sig": "Electronic signatures"
}
ISO_14971 = {
    "risk_analysis": "Risk management around hazards"
}

def tag_requirements(req_text:str)->List[str]:
    tags = []
    if "audit" in req_text.lower():
        tags.append("FDA_PART11:audit_trail")
    if "signature" in req_text.lower():
        tags.append("FDA_PART11:e_sig")
    if "risk" in req_text.lower():
        tags.append("ISO_14971:risk_analysis")
    return tags or ["GENERAL"]

def standards_for_test(req_tags:List[str])->List[str]:
    refs = []
    for t in req_tags:
        if t.startswith("FDA_PART11"):
            refs.append("FDA 21 CFR Part 11")
        if t.startswith("ISO_14971"):
            refs.append("ISO 14971")
    refs.append("IEC 62304")
    return sorted(set(refs))
