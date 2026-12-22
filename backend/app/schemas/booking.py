from pydantic import BaseModel, Field, ConfigDict

class BookingCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    slot_id: int = Field(gt=0)