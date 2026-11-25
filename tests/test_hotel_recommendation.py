from tools.hotel_recommendation import recommend_hotels


def test_recommend_hotels():
    hotels = recommend_hotels(
        city="Delhi",
        max_budget=5000,
        min_stars=3
    )

    print("\nRecommended hotels:")

    for hotel in hotels:
        print(
            hotel["name"],
            "| Rating:", hotel["stars"], "stars",
            "| Price: ₹", hotel["price_per_night"]
        )

    assert isinstance(hotels, list)

    for hotel in hotels:
        assert hotel["city"].lower() == "delhi"
        assert hotel["stars"] >= 3
        assert hotel["price_per_night"] <= 5000

    # Verify rating is descending and price is ascending
    # when ratings are equal.
    sort_keys = [
        (-hotel["stars"], hotel["price_per_night"])
        for hotel in hotels
    ]

    assert sort_keys == sorted(sort_keys)