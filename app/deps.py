from pydantic import BaseModel, Field

class Paging(BaseModel):
    page: int = Field(default=1, ge=1)
    size: int = Field(default=10, ge=1, le=100)

def get_paging(page: int = 1, size: int = 10) -> Paging:
    return Paging(page=page, size=size)