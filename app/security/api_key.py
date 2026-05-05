import os
from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader

API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)


def get_allowed_keys():
    keys_env = os.getenv("API_KEYS", "")
    return {k.strip() for k in keys_env.split(",") if k.strip()}


def require_api_key(x_api_key: str | None = Depends(API_KEY_HEADER)):
    allowed = get_allowed_keys()
    if not allowed:  # Empty = dev mode, no auth
        return True
    if not x_api_key or x_api_key not in allowed:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid or missing API key"
        )
    return True
