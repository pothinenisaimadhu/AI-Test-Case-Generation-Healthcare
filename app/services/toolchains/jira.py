import httpx
from ..config import settings

async def create_test(issue_project_key:str, title:str, description:str, requirement_id:str)->str:
    if not settings.JIRA_BASE_URL:
        return "JIRA-DRY-1"
    async with httpx.AsyncClient() as client:
        url = f"{settings.JIRA_BASE_URL}/rest/api/3/issue"
        auth = (settings.JIRA_CLOUD_EMAIL, settings.JIRA_API_TOKEN)
        payload = {
            "fields": {
                "project": {"key": issue_project_key},
                "summary": title,
                "issuetype": {"name": "Test"},  # Requires Xray or similar
                "description": description,
                "labels": ["auto-generated", requirement_id],
            }
        }
        r = await client.post(url, json=payload, auth=auth)
        r.raise_for_status()
        return r.json()["key"]
