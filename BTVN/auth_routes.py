from fastapi import HTTPException, status
from main import app
from schemas import RegisterRequest, RegisterResponse, LoginRequest, TokenResponse
from storage import users_db
from security import hash_password, verify_password, create_access_token


@app.post("/api/v1/medical/register", response_model=RegisterResponse, status_code=status.HTTP_201_CREATED)
def register(request: RegisterRequest):
    if request.username in users_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Tài khoản đã tồn tại")

    users_db[request.username] = {
        "username": request.username,
        "password_hash": hash_password(request.password),
        "role": request.role
    }

    return RegisterResponse(username=request.username, role=request.role)


@app.post("/api/v1/medical/login", response_model=TokenResponse)
def login(request: LoginRequest):
    user = users_db.get(request.username)

    if user is None or not verify_password(request.password, user["password_hash"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Thông tin đăng nhập không chính xác")

    token = create_access_token(user["username"], user["role"])
    return TokenResponse(access_token=token, token_type="bearer")
