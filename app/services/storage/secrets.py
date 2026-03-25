import os
from google.cloud import secretmanager

def get_secret(name:str, fallback_env:str=None)->str:
    # Use env if provided; otherwise GCP Secret Manager convention "projects/{project}/secrets/{name}/versions/latest"
    env_val = os.getenv(fallback_env or name)
    if env_val:
        return env_val
    sm = secretmanager.SecretManagerServiceClient()
    project_id = os.getenv("PROJECT_ID")
    path = f"projects/{project_id}/secrets/{name}/versions/latest"
    response = sm.access_secret_version(name=path)
    return response.payload.data.decode("utf-8")
