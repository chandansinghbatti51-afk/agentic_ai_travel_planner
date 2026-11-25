from pydantic import ValidationError
from models.hotel import Hotel

hotel_data = {
    "hotel_id": "HOT0001",
    "name": "Grand Palace Hotel",
    "city": "Delhi",
    "stars": 4,
    "price_per_night": 3897,
    "amenities": ["wifi", "pool"]
}

try:
    hotel = Hotel.model_validate(hotel_data)

    print("Hotel validated successfully!")
    print(hotel)

except ValidationError as error:
    print("Hotel validation failed!")
    print(error)