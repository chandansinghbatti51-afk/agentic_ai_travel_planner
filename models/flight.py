from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict, model_validator


class Flight(BaseModel):

    model_config = ConfigDict(
    populate_by_name=True,
    allow_inf_nan=False
    )

    flight_id: str = Field(min_length=1)
    airline: str = Field(min_length=1)

    from_city: str = Field(alias="from", min_length=1)
    to_city: str = Field(alias="to", min_length=1)

    departure_time: datetime
    arrival_time: datetime

    price: float = Field(gt=0)

    @model_validator(mode="after")
    def validate_flight_times(self):
        if self.arrival_time <= self.departure_time:
            raise ValueError("Arrival must be after departure")

        return self