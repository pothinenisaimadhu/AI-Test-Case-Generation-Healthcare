import random
import json
import pandas as pd

# -------------------------
# Predefined pools
# -------------------------
requirements_pool = {
    "Security": [
        "System shall encrypt patient data using AES-256.",
        "System shall enforce multi-factor authentication for all clinicians.",
        "System shall lock out users after 5 failed login attempts.",
        "System shall log all access to electronic health records (EHR).",
        "System shall transmit data using TLS 1.3 encryption."
    ],
    "Data Integrity": [
        "System shall validate ICD-10 codes during diagnosis entry.",
        "System shall prevent duplicate patient IDs.",
        "System shall allow rollback of records within 24 hours of modification.",
        "System shall store audit trails for every database change.",
        "System shall maintain version history of medical records."
    ],
    "Compliance": [
        "System shall generate FDA Part 11 compliant audit logs.",
        "System shall store consent forms according to HIPAA.",
        "System shall ensure GDPR-compliant patient data deletion on request.",
        "System shall meet ISO 13485 quality documentation standards.",
        "System shall follow IEC 62304 for software lifecycle traceability."
    ],
    "Interoperability": [
        "System shall support HL7 data exchange with hospital systems.",
        "System shall export lab results in FHIR format.",
        "System shall integrate with external PACS imaging systems.",
        "System shall provide API access with OAuth 2.0 security.",
        "System shall map SNOMED-CT terms in patient diagnosis."
    ]
}

compliance_tags = {
    "Security": ["HIPAA", "FDA Part 11"],
    "Data Integrity": ["ISO 9001", "ISO 13485"],
    "Compliance": ["HIPAA", "FDA Part 11", "IEC 62304"],
    "Interoperability": ["HL7", "FHIR", "GDPR"]
}

# -------------------------
# Function to generate test cases
# -------------------------
def generate_test_case(requirement, domain):
    steps = []
    expected = ""

    if "encrypt" in requirement.lower():
        steps = ["Step 1: Enter patient record", "Step 2: Inspect stored data"]
        expected = "Data is encrypted with AES-256"
    elif "multi-factor" in requirement.lower():
        steps = ["Step 1: Attempt login with password only", "Step 2: System requests OTP"]
        expected = "Login only succeeds with MFA"
    elif "HL7" in requirement or "FHIR" in requirement:
        steps = ["Step 1: Exchange patient record with external system", "Step 2: Validate message format"]
        expected = "Message follows HL7/FHIR standard"
    else:
        steps = ["Step 1: Trigger requirement-related action", "Step 2: Observe system response"]
        expected = "System behaves as per requirement"

    return {
        "Requirement": requirement,
        "Test Case": {
            "Steps": steps,
            "Expected": expected
        },
        "Compliance": random.sample(compliance_tags[domain], k=1),
        "Domain": domain
    }

# -------------------------
# Generate dataset
# -------------------------
def generate_dataset(n=200):
    dataset = []
    for _ in range(n):
        domain = random.choice(list(requirements_pool.keys()))
        requirement = random.choice(requirements_pool[domain])
        record = generate_test_case(requirement, domain)
        dataset.append(record)
    return dataset

# -------------------------
# Save dataset
# -------------------------
dataset = generate_dataset(300)  # generate 300 samples

# Save JSON
with open("synthetic_testcases.json", "w") as f:
    json.dump(dataset, f, indent=2)

# Save CSV
df = pd.json_normalize(dataset)
df.to_csv("synthetic_testcases.csv", index=False)

print("✅ Dataset generated: synthetic_testcases.json & synthetic_testcases.csv")
