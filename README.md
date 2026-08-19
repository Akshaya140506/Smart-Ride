
# SMART RIDE – Smart Vehicle Rental and Trip Recommendation System

## Project Overview

SmartRide is a beginner-friendly Python console application for vehicle rental management.

The main unique feature is a rule-based Smart Trip Vehicle Recommendation System. It recommends the top 3 available vehicles based on passenger count, budget, trip type, luggage, vehicle health and travel distance.

This is an academic rule-based system, not a trained AI or Machine Learning model.

## Features

1. Customer Registration
2. View Customers
3. Vehicle Management
4. Smart Trip Recommendation
5. Trip Cost Estimation
6. Vehicle Health Monitor
7. Vehicle Booking
8. Payment Simulation
9. Vehicle Return
10. Customer Review
11. Eco Trip Advisor
12. Best Value Vehicle
13. Maintenance Alerts
14. Admin Analytics

## Technologies

- Python
- Python Standard Library
- Lists
- Dictionaries
- Classes and Objects
- Functions
- Loops
- Conditional Statements
- Exception Handling
- datetime

No external packages or database are required.

## Project Structure

SmartRide/
- app.py
- smartride.py
- README.md
- requirements.txt

## How to Run

Open the SmartRide folder in VS Code and run:

```bash
python app.py
```

## Recommendation Score

The Smart Recommendation uses a maximum score of 100:

- Passenger suitability: 30
- Budget suitability: 25
- Trip type suitability: 20
- Luggage suitability: 10
- Vehicle health: 10
- Distance suitability: 5

## Data Storage

The first version stores data in Python lists and objects while the program is running. No database is used.

## Important Note

Fuel cost, toll cost, emission factors and late penalty are fixed academic estimates. They are not real-time values.
