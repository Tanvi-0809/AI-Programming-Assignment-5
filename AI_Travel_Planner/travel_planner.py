# AI Based Travel Planner using Knowledge Base
# Name: Tanvi Gajula
# Roll Number: SE24UCSE025

places = [
    {
        "name": "Hyderabad Heritage Tour",
        "type": "heritage",
        "days": 2,
        "cost": 8000,
        "food": "Hyderabadi Biryani",
        "places": ["Charminar", "Golconda Fort", "Salar Jung Museum"]
    },
    {
        "name": "Goa Beach Tour",
        "type": "beach",
        "days": 3,
        "cost": 15000,
        "food": "Seafood",
        "places": ["Baga Beach", "Fort Aguada", "Calangute Beach"]
    },
    {
        "name": "Jaipur Cultural Tour",
        "type": "heritage",
        "days": 3,
        "cost": 12000,
        "food": "Rajasthani Thali",
        "places": ["Hawa Mahal", "Amber Fort", "City Palace"]
    },
    {
        "name": "Kerala Nature Tour",
        "type": "nature",
        "days": 4,
        "cost": 18000,
        "food": "Kerala Sadya",
        "places": ["Munnar", "Alleppey", "Thekkady"]
    },
    {
        "name": "Delhi History Tour",
        "type": "heritage",
        "days": 2,
        "cost": 10000,
        "food": "North Indian Food",
        "places": ["Red Fort", "India Gate", "Qutub Minar"]
    }
]


def recommend_plan(preference, budget, max_days):
    recommendations = []

    for plan in places:
        if (
            plan["type"].lower() == preference.lower()
            and plan["cost"] <= budget
            and plan["days"] <= max_days
        ):
            recommendations.append(plan)

    return recommendations


def main():
    print("AI Based Travel Planner")
    print("Available preferences: heritage, beach, nature")

    preference = input("Enter your travel preference: ")
    budget = int(input("Enter your maximum budget: "))
    max_days = int(input("Enter maximum number of days: "))

    results = recommend_plan(preference, budget, max_days)

    if results:
        print("\nRecommended Travel Plans:\n")
        for plan in results:
            print("Plan Name:", plan["name"])
            print("Type:", plan["type"])
            print("Days:", plan["days"])
            print("Estimated Cost:", plan["cost"])
            print("Food Recommendation:", plan["food"])
            print("Places to Visit:", ", ".join(plan["places"]))
            print("-" * 40)
    else:
        print("\nNo suitable travel plan found based on your constraints.")


if __name__ == "__main__":
    main()
