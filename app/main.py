from fastapi import FastAPI, Header, HTTPException
from .routers import ingest, generate, traceability, integrations
from .auth.firebase import verify_id_token

app = FastAPI(title="AI TestGen (Healthcare)", version="0.1.0")

@app.middleware("http")
async def firebase_auth(request, call_next):
    id_token = request.headers.get("X-Firebase-Auth")
    if id_token:
        uid = verify_id_token(id_token)
        if not uid:
            raise HTTPException(status_code=401, detail="Invalid Firebase token")
        request.state.uid = uid
    response = await call_next(request)
    return response

app.include_router(ingest.router)
app.include_router(generate.router)
app.include_router(traceability.router)
app.include_router(integrations.router)

@app.get("/healthz")
def healthz():
    return {"status":"ok"}

@app.get("/")
def read_root():
    return {"message": "AI Test Case Generator API is running 🚀"}