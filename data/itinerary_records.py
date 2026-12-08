"""Fields shared by the researched package itineraries."""


def checkpoint_plan(place, first_day, last_day, time, description, onward="", *, confirmation=""):
    return {
        "place": place,
        "first_day": first_day,
        "last_day": last_day,
        "time": time,
        "description": description,
        "onward": onward,
        "confirmation": confirmation,
    }


def evidence(label, source, gap, second_source="", *, fee=None):
    return {
        "label": label,
        "source": source,
        "gap": gap,
        "second_source": second_source,
        "fee": fee,
    }


def price(amount, currency, coverage, *, starting_at=False):
    return {
        "amount": amount,
        "currency": currency,
        "coverage": coverage,
        "starting_at": starting_at,
    }
