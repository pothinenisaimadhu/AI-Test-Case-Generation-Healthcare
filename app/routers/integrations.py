from fastapi import APIRouter
from ..services.toolchains import jira, azure_devops, polarion

router = APIRouter(prefix="/integrations", tags=["integrations"])

@router.post("/jira")
async def push_jira(project_key:str, title:str, description:str, requirement_id:str):
    key = await jira.create_test(project_key, title, description, requirement_id)
    return {"issue_key": key}

@router.post("/azure-devops")
async def push_ado(title:str, steps:list, expected:list):
    id_ = await azure_devops.create_test_case(title, steps, expected)
    return {"work_item_id": id_}

@router.post("/polarion")
async def push_polarion(title:str, description:str):
    id_ = await polarion.create_test(title, description)
    return {"test_id": id_}
