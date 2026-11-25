
import pytest
from pydantic import ValidationError

from models.flight import Flight
from models.hotel import Hotel
from models.place import Place


# ---------------- FLIGHT TESTS ----------------

def test_valid_flight():
    data = {
        "flight_id": "FL0001",
        "airline": "IndiGo",
        "from": "Hyderabad",
        "to": "Delhi",
        "departure_time": "2025-01-04T11:32:00",
        "arrival_time": "2025-01-04T15:32:00",
        "price": 2907
    }

    flight = Flight.model_validate(data)

    assert flight.price == 2907
    assert flight.from_city == "Hyderabad"


def test_negative_flight_price():
    data = {
        "flight_id": "FL0001",
        "airline": "IndiGo",
        "from": "Hyderabad",
        "to": "Delhi",
        "departure_time": "2025-01-04T11:32:00",
        "arrival_time": "2025-01-04T15:32:00",
        "price": -500
    }

    with pytest.raises(ValidationError):
        Flight.model_validate(data)


def test_invalid_flight_time():
    data = {
        "flight_id": "FL0002",
        "airline": "Air India",
        "from": "Hyderabad",
        "to": "Mumbai",
        "departure_time": "2025-01-04T15:00:00",
        "arrival_time": "2025-01-04T11:00:00",
        "price": 3500
    }

    with pytest.raises(ValidationError):
        Flight.model_validate(data)


# ---------------- HOTEL TESTS ----------------

def test_valid_hotel():
    data = {
        "hotel_id": "HOT0001",
        "name": "Grand Palace Hotel",
        "city": "Delhi",
        "stars": 4,
        "price_per_night": 3897,
        "amenities": ["wifi", "pool"]
    }

    hotel = Hotel.model_validate(data)

    assert hotel.stars == 4
    assert hotel.price_per_night == 3897


def test_invalid_hotel_stars():
    data = {
        "hotel_id": "HOT0002",
        "name": "Test Hotel",
        "city": "Delhi",
        "stars": 8,
        "price_per_night": 2500,
        "amenities": ["wifi"]
    }

    with pytest.raises(ValidationError):
        Hotel.model_validate(data)


# ---------------- PLACE TESTS ----------------

def test_valid_place():
    data = {
        "place_id": "PLC0001",
        "name": "Famous Fort",
        "city": "Delhi",
        "type": "lake",
        "rating": 4.6
    }

    place = Place.model_validate(data)

    assert place.rating == 4.6


def test_invalid_place_rating():
    data = {
        "place_id": "PLC0002",
        "name": "Test Place",
        "city": "Delhi",
        "type": "museum",
        "rating": 6.5
    }

    with pytest.raises(ValidationError):
        Place.model_validate(data)
