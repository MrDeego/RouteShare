from fastapi import FastAPI, Query
from route_matching import match_orders
from orders import orders

app = FastAPI(
    title="RouteShare API",
    description="Community-driven logistics platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "project": "RouteShare",
        "status": "Running",
        "version": "0.1.0"
    }


@app.get("/orders")
def get_orders():
    return orders


@app.get("/match")
def find_matches(
    start_lat: float = Query(ge=-90, le=90),
    start_lon: float = Query(ge=-180, le=180),
    end_lat: float = Query(ge=-90, le=90),
    end_lon: float = Query(ge=-180, le=180),
    max_detour: float = Query(default=2, ge=0)
):
    start = [start_lat, start_lon]
    end = [end_lat, end_lon]

    matches = match_orders(
        start, end, orders, max_detour
    )

    return {
        "total_matches": len(matches),
        "matching_orders": matches
    }