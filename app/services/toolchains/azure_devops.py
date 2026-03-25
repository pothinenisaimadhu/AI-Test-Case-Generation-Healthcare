import base64
import httpx
from ..config import settings

async def create_test_case(title:str, steps:list, expected:list)->str:
    if not settings.ADO_ORG_URL:
        return "ADO-DRY-1"
    pat = settings.ADO_PAT
    auth = base64.b64encode(f':{pat}'.encode()).decode()
    headers = {
        "Authorization": f"Basic {auth}",
        "Content-Type": "application/json-patch+json"
    }
    url = f"{settings.ADO_ORG_URL}/{settings.ADO_PROJECT}/_apis/wit/workitems/$Test%20Case?api-version=7.0"
    ops = [
        {"op":"add","path":"/fields/System.Title","value":title},
        {"op":"add","path":"/fields/Microsoft.VSTS.TCM.Steps","value":"\n".join(steps)},
    ]
    async with httpx.AsyncClient() as client:
        r = await client.post(url, headers=headers, json=ops)
        r.raise_for_status()
        return str(r.json()["id"])
