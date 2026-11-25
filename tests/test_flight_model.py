from pydantic import ValidationError
from models.flight import Flight

flight_data = {
    "flight_id": "FL0001",
    "airline": "IndiGo",
    "from": "Hyderabad",
    "to": "Delhi",
    "departure_time": "2025-01-04T11:32:00",
    "arrival_time": "2025-01-04T15:32:00",
    "price": 2907
}

try:
    flight = Flight.model_validate(flight_data)
    print("Flight validated successfully!")
    print(flight)

except ValidationError as error:
    print("Flight validation failed!")
    print(error)