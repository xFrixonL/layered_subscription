# layered_subscription

Layered architecture version of the spaghetti_subscription project.

## Description
A structured CRUD application that implements a 3-layer monolithic architecture (Presentation, Business, and Data) to demonstrate Clean Code principles.

## Architecture Layers
- Presentation (Controllers): Handles HTTP requests and UI flow.
- Business Logic (Services): Manages tax calculations and business rules.
- Data Access (Repositories): Handles JSON file persistence.
- Models: Defines the data structures.

## Clean Code Improvements
- Separation of Concerns: Logic is no longer mixed with UI.
- DRY (Don't Repeat Yourself): Centralized data access and calculations.
- Maintainability: Easy to change storage or business rules without affecting the UI.

## Tech Stack
- Python
- Flask (using Jinja2 templates)

## How to Run
1. Install Flask: `pip install flask`
2. Run the app: `python app.py`
3. Open browser: `http://127.0.0.1:5000`