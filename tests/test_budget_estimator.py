from tools.budget_estimator import estimate_budget


def test_estimate_budget():

    result = estimate_budget(
        flight_cost=3000,
        hotel_cost_per_night=2000,
        number_of_nights=3,
        food_cost_per_day=800,
        number_of_days=4,
        activity_cost=1500
    )

    print("\nBudget Estimation Results:")

    for category, amount in result.items():
        print(f"{category}: {amount}")

    assert result["flight_cost"] == 3000
    assert result["hotel_cost"] == 6000
    assert result["food_cost"] == 3200
    assert result["activity_cost"] == 1500
    assert result["total_budget"] == 13700