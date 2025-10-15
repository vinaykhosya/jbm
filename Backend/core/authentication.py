from fastapi import Request, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from core.security import decodeJWT

class UnicornException(Exception):
    def __init__(self, message: str, status_code: int):
        self.message = message
        self.status_code = status_code


class JWTBearer(HTTPBearer):
    def __init__(self, header_name: str = "Authorization", auto_error: bool = True):
        super().__init__(auto_error=auto_error)
        self.header_name = header_name

    async def __call__(self, request: Request) -> HTTPAuthorizationCredentials:
        # Fetch the authorization credentials from the specified header
        authorization: str = request.headers.get(self.header_name, "")
        if not authorization:
            raise UnicornException(
                status_code=403,
                message=f"Missing {self.header_name} header."
            )

        # Extract the credentials from the header
        scheme, token = self.get_authorization_scheme_param(authorization)
        if scheme.lower() != "bearer":
            raise UnicornException(
                status_code=403,
                message=f"Invalid authentication scheme: {scheme}."
            )

        if not self.verify_jwt(token):
            raise UnicornException(
                status_code=403,
                message="Invalid or expired token."
            )

        return HTTPAuthorizationCredentials(scheme=scheme, credentials=token)

    def get_authorization_scheme_param(self, authorization: str):
        if not authorization:
            return "", ""
        parts = authorization.split()
        return parts[0], parts[1] if len(parts) > 1 else ""

    def verify_jwt(self, jwt_token: str) -> bool:
        try:
            payload = decodeJWT(jwt_token)
            return payload is not None
        except Exception:
            return False

auth_scheme = JWTBearer("Authorization")