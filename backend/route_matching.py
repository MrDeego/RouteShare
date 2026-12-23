from math import radians, sin, cos, sqrt, atan2


def distance(a, b):
    lat1, lon1 = map(radians, a)
    lat2, lon2 = map(radians, b)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    h = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    )

    h = min(1, max(0, h))

    return 6371 * 2 * atan2(sqrt(h), sqrt(1 - h))


def match_orders(start, end, orders, max_detour=2):
    original_distance = distance(start, end)
    matches = []

    for order in orders:
        pickup = order["pickup"]
        dropoff = order["dropoff"]

        delivery_distance = (
            distance(start, pickup)
            + distance(pickup, dropoff)
            + distance(dropoff, end)
        )

        detour = max(0, delivery_distance - original_distance)

        if detour <= max_detour:
            matches.append({
                **order,
                "detour_km": round(detour, 2)
            })

    return sorted(matches, key=lambda x: x["detour_km"])