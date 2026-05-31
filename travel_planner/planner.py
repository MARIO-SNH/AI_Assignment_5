travel_knowledge_base = {
    "Paris": {
        "places": {
            "history": ["Louvre Museum", "Notre-Dame Cathedral"],
            "romantic": ["Eiffel Tower", "Seine River Cruise"],
            "food": ["French Bakery", "Traditional French Restaurant"]
        },
        "average_cost_per_day": 180
    },
    "Napa": {
        "places": {
            "wine": ["Napa Valley Wine Train", "Castello di Amorosa"],
            "nature": ["Bothe-Napa Valley State Park"],
            "food": ["Farm-to-table Restaurant", "Italian Bistro"]
        },
        "average_cost_per_day": 220
    },
    "Tokyo": {
        "places": {
            "anime": ["Akihabara", "Ghibli Museum"],
            "culture": ["Senso-ji Temple", "Meiji Shrine"],
            "food": ["Ramen Street", "Tsukiji Outer Market"]
        },
        "average_cost_per_day": 160
    },
    "Goa": {
        "places": {
            "beach": ["Baga Beach", "Calangute Beach"],
            "history": ["Fort Aguada", "Basilica of Bom Jesus"],
            "food": ["Seafood Shack", "Goan Curry Restaurant"]
        },
        "average_cost_per_day": 80
    }
}


def create_travel_plan(city, days, budget, interests):
    if city not in travel_knowledge_base:
        return "City not found in the knowledge base."

    city_data = travel_knowledge_base[city]
    total_cost = city_data["average_cost_per_day"] * days

    plan = []
    selected_places = []

    for interest in interests:
        if interest in city_data["places"]:
            selected_places.extend(city_data["places"][interest])

    if not selected_places:
        selected_places = ["General city sightseeing", "Local food experience"]

    for day in range(1, days + 1):
        place = selected_places[(day - 1) % len(selected_places)]
        plan.append(f"Day {day}: Visit {place}")

    result = "\nAI-Based Travel Plan\n"
    result += "=" * 30 + "\n"
    result += f"Destination: {city}\n"
    result += f"Days: {days}\n"
    result += f"Budget: ${budget}\n"
    result += f"Estimated Cost: ${total_cost}\n\n"

    result += "Personalized Plan:\n"
    for item in plan:
        result += item + "\n"

    if total_cost <= budget:
        result += "\nBudget Status: Within budget"
    else:
        result += "\nBudget Status: Over budget. Consider reducing days or choosing cheaper activities."

    return result


if __name__ == "__main__":
    city = input("Enter city: ")
    days = int(input("Enter number of days: "))
    budget = int(input("Enter budget in dollars: "))
    interests = input("Enter interests separated by comma: ").split(",")

    interests = [interest.strip().lower() for interest in interests]

    print(create_travel_plan(city, days, budget, interests))