from tools.flight_search import search_flights


def test_search_flights():
    flights = search_flights("Hyderabad", "Delhi")

    print("\nAvailable flights:")

    for flight in flights:
        print(
            flight["flight_id"],
            flight["airline"],
            flight["from"],
            "->",
            flight["to"],
            "₹", flight["price"]
        )

    assert isinstance(flights, list)

    # Verify that all returned flights match the requested route.
    for flight in flights:
        assert flight["from"].lower() == "hyderabad"
        assert flight["to"].lower() == "delhi"

    # Verify that results are sorted by price.
    prices = [flight["price"] for flight in flights]
    assert prices == sorted(prices)