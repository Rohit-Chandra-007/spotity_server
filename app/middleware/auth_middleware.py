from typing import Annotated

import jwt
from fastapi import Header, HTTPException

from app.core.security import decode_access_token


def auth_middleware(
    x_auth_token: Annotated[
        str | None, Header(alias="x-auth-token", convert_underscores=False)
    ],
):
    try:
        if not x_auth_token:
            raise HTTPException(status_code=401, detail="No auth token, access denied")

        verified_token = decode_access_token(x_auth_token)
        if not verified_token:
            raise HTTPException(
                status_code=401,
                detail="Token verification failed, authorization denied",
            )

        uid = verified_token.get("id")
        if not uid:
            raise HTTPException(status_code=401, detail="Token missing user id")

        return {"uid": uid, "token": x_auth_token}
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=401, detail="Token is not valid, authorization failed"
        )
