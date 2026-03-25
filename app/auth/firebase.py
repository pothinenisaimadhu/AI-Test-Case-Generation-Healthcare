from typing import Optional
import firebase_admin
from firebase_admin import auth, credentials
from ..config import settings

_initialized = False
def ensure_init():
    global _initialized
    if _initialized:
        return
    if not firebase_admin._apps:
        try:
            firebase_admin.initialize_app()
        except Exception:
            # local dev without creds
            pass
    _initialized = True

def verify_id_token(id_token:str)->Optional[str]:
    ensure_init()
    try:
        decoded = auth.verify_id_token(id_token)
        return decoded.get("uid")
    except Exception:
        return None
