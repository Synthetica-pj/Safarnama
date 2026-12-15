"""Fictional review content for the Safarnama class demo."""

from collections import Counter
from random import Random

from data.catalog import PACKAGES


NAMES = (
    "Amna Tariq", "Bilal Rauf", "Dania Saeed", "Farah Iqbal", "Hadi Mir", "Hafsa Nawaz",
    "Iman Qureshi", "Junaid Shah", "Kiran Aziz", "Maha Karim", "Mina Yusuf", "Nabeel Akhtar",
    "Nadia Hassan", "Owais Malik", "Rida Anwar", "Saira Awan", "Sami Rahman", "Sara Bashir",
    "Taha Ahmed", "Urooj Aslam", "Waleed Noor", "Zain Abbas", "Zara Rashid", "Zoya Adeel",
)

# These comments are about the example itinerary and the information a traveler needs.
REVIEWS = (
    (5, "The map made the order easy to follow, especially the leg after {first}."),
    (4, "I like {middle} as a separate stop. A list of nearby places to stay would help me choose a base."),
    (5, "Having the price per person on the card made this easy to compare with the other packages."),
    (4, "This is a good starting plan for {country}. I’d check the transfer around {last} before booking a room."),
    (5, "The notes for {first} gave me a clear place to start planning."),
    (3, "Useful itinerary. I’d want a confirmed transport quote and a backup before deciding."),
    (4, "The order of stops makes sense. I’d keep a free afternoon near {middle}."),
    (5, "I’d share this route with my group. The numbered checkpoints are easy to discuss together."),
    (4, "The return from {last} is worth planning early. I was glad it had its own section."),
    (4, "It’s helpful to see which costs are estimates before comparing hotels."),
    (5, "The route through {middle} was the part that made me save this package."),
    (3, "I’d need more detail about luggage on transfer days. The itinerary gives me the right questions to ask."),
    (4, "I like the way the arrival and last travel day have their own space in the plan."),
    (5, "This helped me see how {first} and {last} fit into the same trip."),
    (4, "I’d spend a little longer at {middle}. Seeing the full route made that trade-off easier."),
    (5, "A clear outline for getting around {country}, with enough detail to look up each stop."),
    (4, "The notes are easy to scan. I’d ask about accessibility and the exact pickup point at {first}."),
    (5, "The printable itinerary is handy for taking the plan along on transfer days."),
    (4, "The final stop at {last} makes this route appealing. I’d book the airport transfer separately."),
    (3, "The route looks promising. I’d wait for dated admission and transport details before committing."),
)


def build_profile_reviews(supplied):
    """Keep supplied examples and choose a stable total for each itinerary."""
    result = [dict(review, from_profile=True) for review in supplied]
    counts = Counter(review["id"] for review in supplied)
    for package in PACKAGES:
        package_id = package["id"]
        stops = package["route"][1:-1]
        place = {"country": package["country"], "first": stops[0], "middle": stops[len(stops) // 2],
                 "last": stops[-1]}
        rng = Random(package_id)
        additional = rng.randint(2, 10) - counts[package_id]
        for name, (stars, text) in zip(rng.sample(NAMES, additional), rng.sample(REVIEWS, additional)):
            result.append({"id": package_id, "name": name, "stars": stars,
                           "text": text.format(**place), "from_profile": True})
    return result
