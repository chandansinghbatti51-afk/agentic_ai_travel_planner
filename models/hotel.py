from pydantic import BaseModel, Field, ConfigDict


class Hotel(BaseModel):

    model_config = ConfigDict(allow_inf_nan=False)

    hotel_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    city: str = Field(min_length=1)

    stars: int = Field(ge=1, le=5)

    price_per_night: float = Field(gt=0)

    amenities: list[str] = Field(default_factory=list)