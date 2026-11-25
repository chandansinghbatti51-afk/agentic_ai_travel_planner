from tools.places_discovery import discover_places


def test_discover_places():
    places = discover_places(
        city="Delhi",
        category="lake",
        min_rating=4.0
    )

    print("\nDiscovered tourist places:")

    for place in places:
        print(
            place["name"],
            "| Category:", place["type"],
            "| Rating:", place["rating"]
        )

    assert isinstance(places, list)

    for place in places:
        assert place["city"].lower() == "delhi"
        assert place["type"].lower() == "lake"
        assert place["rating"] >= 4.0

    # Verify that places are sorted by rating,
    # from highest to lowest.
    ratings = [place["rating"] for place in places]

    assert ratings == sorted(ratings, reverse=True)