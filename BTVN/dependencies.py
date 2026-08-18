from fastapi import Depends, Header, HTTPException, status
from security import decode_access_token


def get_current_user(authorization: str = Header(None)) -> dict:
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Chưa xác thực")

    token = authorization.split(" ")[1]

    try:
        payload = decode_access_token(token)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token không hợp lệ hoặc đã hết hạn")

    username = payload.get("sub")
    role = payload.get("role")

    if username is None or role is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token không hợp lệ")

    return {"username": username, "role": role}


def require_doctor(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user["role"] != "doctor":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Không đủ quyền hạn")
    return current_user
