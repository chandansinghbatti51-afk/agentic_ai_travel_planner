def estimate_budget(
    flight_cost,
    hotel_cost_per_night,
    number_of_nights,
    food_cost_per_day,
    number_of_days,
    activity_cost
):
    """
    Estimate the total travel budget.
    """

    total_hotel_cost = hotel_cost_per_night * number_of_nights

    total_food_cost = food_cost_per_day * number_of_days

    total_budget = (
        flight_cost
        + total_hotel_cost
        + total_food_cost
        + activity_cost
    )

    return {
        "flight_cost": flight_cost,
        "hotel_cost": total_hotel_cost,
        "food_cost": total_food_cost,
        "activity_cost": activity_cost,
        "total_budget": total_budget
    }