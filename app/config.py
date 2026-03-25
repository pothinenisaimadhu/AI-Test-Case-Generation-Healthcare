import os

class Settings:
    PROJECT_ID: str = os.getenv("PROJECT_ID", "demo")
    VERTEX_LOCATION: str = os.getenv("VERTEX_LOCATION", "us-central1")
    VERTEX_MODEL: str = os.getenv("VERTEX_MODEL", "gemini-1.5-flash")
    VERTEX_DRY_RUN: bool = os.getenv("VERTEX_DRY_RUN", "true").lower() == "true"

    BQ_DATASET: str = os.getenv("BQ_DATASET", "aitestgen")
    BQ_TABLE_TESTS: str = os.getenv("BQ_TABLE_TESTS", "tests")
    BQ_TABLE_REQUIREMENTS: str = os.getenv("BQ_TABLE_REQUIREMENTS", "requirements")
    BQ_TABLE_LINKS: str = os.getenv("BQ_TABLE_LINKS", "links")

    FIREBASE_PROJECT_ID: str = os.getenv("FIREBASE_PROJECT_ID", "")

    JIRA_BASE_URL: str = os.getenv("JIRA_BASE_URL", "")
    JIRA_CLOUD_EMAIL: str = os.getenv("JIRA_CLOUD_EMAIL", "")
    JIRA_API_TOKEN: str = os.getenv("JIRA_API_TOKEN", "")

    ADO_ORG_URL: str = os.getenv("ADO_ORG_URL", "")
    ADO_PROJECT: str = os.getenv("ADO_PROJECT", "")
    ADO_PAT: str = os.getenv("ADO_PAT", "")

    POLARION_BASE_URL: str = os.getenv("POLARION_BASE_URL", "")
    POLARION_USERNAME: str = os.getenv("POLARION_USERNAME", "")
    POLARION_PASSWORD: str = os.getenv("POLARION_PASSWORD", "")

    # Privacy
    PII_MASKING: bool = os.getenv("PII_MASKING", "true").lower() == "true"
    RETENTION_DAYS: int = int(os.getenv("RETENTION_DAYS", "30"))

settings = Settings()
