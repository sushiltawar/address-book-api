from datetime import datetime
from pydantic import BaseModel, Field

class AddressCreate(BaseModel):
    name: str
    street: str
    city: str
    latitude: float = Field(title='latitute', ge=-90, le=90)
    longitude: float = Field(title='longitude', ge=-180, le=180)

class AddressUpdate(AddressCreate):
    pass

class AddressResponse(AddressCreate):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
