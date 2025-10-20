from fastapi import APIRouter, HTTPException, Path, Depends, Query
from typing import List
from ..schemas import UserCreate, UserOut, UserUpdate
from ..auth import get_current_user

router = APIRouter()

# simple in-memory store
USERS: list[UserOut] = []
_next_id = 1

@router.get("/", response_model=List[UserOut])
def list_users(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=100)):
    return USERS[skip:skip+limit]

@router.post("/", response_model=UserOut, status_code=201)
def create_user(user: UserCreate):
    global _next_id
    # check unique email
    if any(u.email == user.email for u in USERS):
        raise HTTPException(status_code=400, detail="Email already exists")
    new_user = UserOut(id=_next_id, name=user.name, email=user.email)
    USERS.append(new_user)
    _next_id += 1
    return new_user

@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int = Path(..., ge=1)):
    for u in USERS:
        if u.id == user_id:
            return u
    raise HTTPException(status_code=404, detail="User not found")

@router.put("/{user_id}", response_model=UserOut)
def update_user(user_id: int, payload: UserUpdate):
    for i, u in enumerate(USERS):
        if u.id == user_id:
            updated = u.model_copy(update=payload.model_dump(exclude_unset=True))
            USERS[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="User not found")

@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, current_user: dict = Depends(get_current_user)):
    for i, u in enumerate(USERS):
        if u.id == user_id:
            USERS.pop(i)
            return
    raise HTTPException(status_code=404, detail="User not found")