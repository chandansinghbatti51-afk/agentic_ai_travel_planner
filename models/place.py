from pydantic import BaseModel, Field, ConfigDict


class Place(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)

    place_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    city: str = Field(min_length=1)
    type: str = Field(min_length=1)

    rating: float = Field(ge=0, le=5)