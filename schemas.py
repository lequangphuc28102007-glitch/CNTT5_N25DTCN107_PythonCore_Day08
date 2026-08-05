from pydantic import BaseModel


class BookBase(BaseModel):
    code: str
    title: str
    price: float
    pages: int


class BookCreate(BookBase):
    pass


class BookResponse(BookBase):
    id: int

    class Config:
        from_attributes = True