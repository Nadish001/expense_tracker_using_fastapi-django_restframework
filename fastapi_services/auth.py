from django.contrib.auth.models import User
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from rest_framework.authtoken.models import Token
bearer = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer),
) -> User:
    token = (
        Token.objects.select_related("user")
        .filter(key=credentials.credentials, user__is_active=True)
        .first()
    )
    if token is None:
        raise HTTPException(status_code=401, detail="Invalid token")
    return token.user