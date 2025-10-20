from fastapi import APIRouter, HTTPException, Path, Query
from typing import List
from ..schemas import ItemCreate, ItemOut, ItemUpdate

router = APIRouter()

ITEMS: list[ItemOut] = []
_next_id = 1

@router.get("/", response_model=List[ItemOut])
def list_items(owner_id: int | None = Query(None, ge=1)):
    if owner_id is None:
        return ITEMS
    return [it for it in ITEMS if it.owner_id == owner_id]

@router.post("/", response_model=ItemOut, status_code=201)
def create_item(item: ItemCreate, owner_id: int = Query(..., ge=1)):
    global _next_id
    new_item = ItemOut(id=_next_id, owner_id=owner_id, **item.model_dump())
    ITEMS.append(new_item)
    _next_id += 1
    return new_item

@router.get("/{item_id}", response_model=ItemOut)
def get_item(item_id: int = Path(..., ge=1)):
    for it in ITEMS:
        if it.id == item_id:
            return it
    raise HTTPException(status_code=404, detail="Item not found")

@router.patch("/{item_id}", response_model=ItemOut)
def patch_item(item_id: int, payload: ItemUpdate):
    for i, it in enumerate(ITEMS):
        if it.id == item_id:
            updated = it.model_copy(update=payload.model_dump(exclude_unset=True))
            ITEMS[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Item not found")

@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: int):
    for i, it in enumerate(ITEMS):
        if it.id == item_id:
            ITEMS.pop(i)
            return
    raise HTTPException(status_code=404, detail="Item not found")