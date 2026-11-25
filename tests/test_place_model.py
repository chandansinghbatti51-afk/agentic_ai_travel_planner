from pydantic import ValidationError
from models.place import Place

place_data = {
    "place_id": "PLC0001",
    "name": "Famous Fort",
    "city": "Delhi",
    "type": "lake",
    "rating": 4.6
}

try:
    place = Place.model_validate(place_data)

    print("Place validated successfully!")
    print(place)

except ValidationError as error:
    print("Place validation failed!")
    print(error)