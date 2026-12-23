# RouteShare

A community-driven logistics platform that connects local
merchants, customers and everyday commuters to facilitate
cost-effective and sustainable last-mile deliveries.

## Problem Statement

Traditional delivery systems often require dedicated
delivery journeys, increasing transportation costs and
environmental impact.

RouteShare aims to utilise existing commuter journeys
to deliver products from local merchants.

## Implemented Features

- FastAPI REST API backend
- Haversine-based geographic distance calculation
- Geospatial delivery matching
- Configurable maximum travel detour
- Delivery filtering and ranking
- Interactive Swagger API documentation
- Simulated delivery order dataset

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Server status |
| GET | /orders | Available orders |
| GET | /match | Find matching deliveries |

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Git and GitHub

## Getting Started

Install dependencies:

    pip install -r requirements.txt

Start the server:

    cd backend
    python -m uvicorn main:app --reload

API documentation:

    http://127.0.0.1:8000/docs

## Current Limitations

- Uses simulated delivery orders
- Uses geographic distances rather than actual road routes
- Database and frontend are under development

## Future Enhancements

- Real-world road routing
- PostgreSQL database integration
- React frontend
- Merchant inventory management
- Delivery assignment and tracking
- Environmental impact estimation

## Project Status

Active development - v0.1.0

Initial backend prototype implemented and manually tested.
