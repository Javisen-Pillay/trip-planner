from datetime import date, timedelta

from app.schemas.trip import TripRequest


def get_evaluation_dataset():
    start_date = date.today() + timedelta(days=30)

    scenarios = [
        {
            "name": "Paris cultural trip",
            "destination": "Paris, France",
            "duration": 3,
            "budget": 3500,
            "travelers": 1,
            "interests": ["Culture", "History"],
        },
        {
            "name": "Tokyo food and culture",
            "destination": "Tokyo, Japan",
            "duration": 5,
            "budget": 6000,
            "travelers": 2,
            "interests": ["Food", "Culture"],
        },
        {
            "name": "London architecture trip",
            "destination": "London, United Kingdom",
            "duration": 4,
            "budget": 3000,
            "travelers": 1,
            "interests": ["History", "Architecture"],
        },
        {
            "name": "Rome restrictive budget",
            "destination": "Rome, Italy",
            "duration": 3,
            "budget": 500,
            "travelers": 2,
            "interests": ["History", "Food"],
        },
    ]

    dataset = []

    for scenario in scenarios:
        trip = TripRequest(
            destination=scenario["destination"],
            departureCity="Ottawa, Canada",
            startDate=start_date,
            endDate=start_date + timedelta(days=scenario["duration"] - 1),
            budget=scenario["budget"],
            travelers=scenario["travelers"],
            interests=scenario["interests"],
        )

        dataset.append(
            {
                "name": scenario["name"],
                "trip": trip,
            }
        )

    return dataset
