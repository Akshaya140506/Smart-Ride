
from datetime import datetime

vehicles = []
customers = []
bookings = []
payments = []
reviews = []

FUEL_COST = {
    "Petrol": 8,
    "Diesel": 7,
    "Electric": 3
}

EMISSION_FACTOR = {
    "Petrol": 0.21,
    "Diesel": 0.25,
    "Electric": 0.05
}


class Vehicle:
    def __init__(self, vehicle_id, vehicle_number, brand, model, vehicle_type,
                 seating_capacity, fuel_type, price_per_day, luggage_capacity,
                 engine, brakes, tyres, general_condition,
                 last_service, next_service, status="Available"):
        self.vehicle_id = vehicle_id
        self.vehicle_number = vehicle_number
        self.brand = brand
        self.model = model
        self.vehicle_type = vehicle_type
        self.seating_capacity = seating_capacity
        self.fuel_type = fuel_type
        self.price_per_day = price_per_day
        self.luggage_capacity = luggage_capacity
        self.engine = engine
        self.brakes = brakes
        self.tyres = tyres
        self.general_condition = general_condition
        self.last_service = last_service
        self.next_service = next_service
        self.status = status

    def name(self):
        return self.brand + " " + self.model

    def health_score(self):
        return round((self.engine + self.brakes + self.tyres + self.general_condition) / 4, 2)


class Customer:
    def __init__(self, customer_id, name, phone):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone


def initialize_sample_data():
    if vehicles:
        return

    sample = [
        Vehicle(1, "TN01AB1234", "Hyundai", "Creta", "SUV", 5, "Petrol", 2500, "High",
                95, 92, 90, 94, "2026-08-01", "2026-11-01"),
        Vehicle(2, "TN02CD5678", "Maruti", "Swift", "Hatchback", 5, "Petrol", 1500, "Medium",
                88, 90, 85, 89, "2026-07-15", "2026-10-15"),
        Vehicle(3, "TN03EF9012", "Toyota", "Innova", "MUV", 7, "Diesel", 3000, "High",
                96, 95, 94, 96, "2026-08-05", "2026-11-05"),
        Vehicle(4, "TN04GH3456", "Mahindra", "Thar", "SUV", 4, "Diesel", 2800, "Medium",
                91, 89, 93, 90, "2026-07-25", "2026-10-25"),
        Vehicle(5, "TN05IJ7890", "Honda", "City", "Sedan", 5, "Petrol", 2000, "Medium",
                90, 91, 88, 92, "2026-08-03", "2026-11-03")
    ]
    vehicles.extend(sample)


def input_int(message, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(message))
            if minimum is not None and value < minimum:
                print("Please enter a valid value.")
                continue
            if maximum is not None and value > maximum:
                print("Please enter a valid value.")
                continue
            return value
        except ValueError:
            print("Please enter a number.")


def input_float(message, minimum=None):
    while True:
        try:
            value = float(input(message))
            if minimum is not None and value < minimum:
                print("Please enter a valid value.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def input_text(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("Input cannot be empty.")


def find_vehicle(vehicle_id):
    for vehicle in vehicles:
        if vehicle.vehicle_id == vehicle_id:
            return vehicle
    return None


def find_customer(customer_id):
    for customer in customers:
        if customer.customer_id == customer_id:
            return customer
    return None


def find_booking(booking_id):
    for booking in bookings:
        if booking["booking_id"] == booking_id:
            return booking
    return None


def display_vehicle(vehicle):
    print("-" * 60)
    print("Vehicle ID       :", vehicle.vehicle_id)
    print("Vehicle Number   :", vehicle.vehicle_number)
    print("Vehicle          :", vehicle.name())
    print("Type             :", vehicle.vehicle_type)
    print("Seats            :", vehicle.seating_capacity)
    print("Fuel             :", vehicle.fuel_type)
    print("Price/Day        : ₹", vehicle.price_per_day)
    print("Luggage          :", vehicle.luggage_capacity)
    print("Health           :", vehicle.health_score(), "/100")
    print("Last Service     :", vehicle.last_service)
    print("Next Service     :", vehicle.next_service)
    print("Status           :", vehicle.status)


def add_vehicle():
    print("\nADD VEHICLE")
    vehicle_id = len(vehicles) + 1
    number = input_text("Vehicle number: ")
    brand = input_text("Brand: ")
    model = input_text("Model: ")
    vehicle_type = input_text("Vehicle type: ")
    seats = input_int("Seating capacity: ", 1)
    fuel = input_text("Fuel type (Petrol/Diesel/Electric): ").title()
    if fuel not in FUEL_COST:
        fuel = "Petrol"
    price = input_float("Price per day: ₹", 1)
    luggage = input_text("Luggage capacity (Low/Medium/High): ").title()
    if luggage not in ["Low", "Medium", "High"]:
        luggage = "Medium"

    engine = input_int("Engine condition (0-100): ", 0, 100)
    brakes = input_int("Brake condition (0-100): ", 0, 100)
    tyres = input_int("Tyre condition (0-100): ", 0, 100)
    general = input_int("General condition (0-100): ", 0, 100)
    last_service = input_text("Last service date (YYYY-MM-DD): ")
    next_service = input_text("Next service date (YYYY-MM-DD): ")

    vehicle = Vehicle(vehicle_id, number, brand, model, vehicle_type, seats, fuel,
                      price, luggage, engine, brakes, tyres, general,
                      last_service, next_service)
    vehicles.append(vehicle)
    print("Vehicle added successfully.")


def view_vehicles():
    print("\nALL VEHICLES")
    if not vehicles:
        print("No vehicles found.")
        return
    for vehicle in vehicles:
        display_vehicle(vehicle)


def search_vehicle():
    keyword = input_text("Enter vehicle ID, number, brand or model: ").lower()
    found = False
    for vehicle in vehicles:
        if (keyword in str(vehicle.vehicle_id).lower()
                or keyword in vehicle.vehicle_number.lower()
                or keyword in vehicle.brand.lower()
                or keyword in vehicle.model.lower()):
            display_vehicle(vehicle)
            found = True
    if not found:
        print("Vehicle not found.")


def update_vehicle():
    vehicle_id = input_int("Enter vehicle ID to update: ", 1)
    vehicle = find_vehicle(vehicle_id)
    if vehicle is None:
        print("Vehicle not found.")
        return

    print("Press Enter to keep the existing value.")
    value = input("Brand [" + vehicle.brand + "]: ").strip()
    if value:
        vehicle.brand = value
    value = input("Model [" + vehicle.model + "]: ").strip()
    if value:
        vehicle.model = value
    value = input("Vehicle type [" + vehicle.vehicle_type + "]: ").strip()
    if value:
        vehicle.vehicle_type = value
    value = input("Price per day [" + str(vehicle.price_per_day) + "]: ").strip()
    if value:
        try:
            if float(value) > 0:
                vehicle.price_per_day = float(value)
        except ValueError:
            print("Invalid price. Old value kept.")
    print("Vehicle updated successfully.")


def delete_vehicle():
    vehicle_id = input_int("Enter vehicle ID to delete: ", 1)
    vehicle = find_vehicle(vehicle_id)
    if vehicle is None:
        print("Vehicle not found.")
        return
    if vehicle.status != "Available":
        print("Only available vehicles can be deleted.")
        return
    vehicles.remove(vehicle)
    print("Vehicle deleted successfully.")


def change_vehicle_status():
    vehicle_id = input_int("Enter vehicle ID: ", 1)
    vehicle = find_vehicle(vehicle_id)
    if vehicle is None:
        print("Vehicle not found.")
        return

    print("1. Available")
    print("2. Rented")
    print("3. Maintenance")
    choice = input_int("Choose status: ", 1, 3)
    status = ["Available", "Rented", "Maintenance"][choice - 1]
    vehicle.status = status
    print("Vehicle status changed to", status)


def vehicle_management():
    while True:
        print("\nVEHICLE MANAGEMENT")
        print("1. Add Vehicle")
        print("2. View Vehicles")
        print("3. Search Vehicle")
        print("4. Update Vehicle")
        print("5. Delete Vehicle")
        print("6. Change Vehicle Status")
        print("7. Back")
        choice = input_int("Enter choice: ", 1, 7)

        if choice == 1:
            add_vehicle()
        elif choice == 2:
            view_vehicles()
        elif choice == 3:
            search_vehicle()
        elif choice == 4:
            update_vehicle()
        elif choice == 5:
            delete_vehicle()
        elif choice == 6:
            change_vehicle_status()
        else:
            break


def register_customer():
    customer_id = len(customers) + 1
    name = input_text("Customer name: ")
    phone = input_text("Phone number: ")
    customers.append(Customer(customer_id, name, phone))
    print("Customer registered successfully. Customer ID:", customer_id)


def view_customers():
    if not customers:
        print("No customers registered.")
        return
    print("\nCUSTOMERS")
    for customer in customers:
        print(customer.customer_id, "-", customer.name, "-", customer.phone)


def select_customer():
    view_customers()
    if not customers:
        return None
    customer_id = input_int("Enter customer ID: ", 1)
    customer = find_customer(customer_id)
    if customer is None:
        print("Customer not found.")
    return customer


def trip_type_score(vehicle_type, trip_type):
    vehicle_type = vehicle_type.lower()
    if trip_type == "City":
        return 20 if vehicle_type in ["Hatchback", "Sedan"] else 16
    if trip_type == "Highway":
        return 20 if vehicle_type in ["SUV", "Sedan", "MUV"] else 14
    if trip_type == "Off-road":
        return 20 if vehicle_type == "SUV" else 8
    return 0


def luggage_score(capacity, level):
    levels = {"Low": 1, "Medium": 2, "High": 3}
    return 10 if levels[capacity] >= levels[level] else 5


def distance_score(vehicle, distance):
    if distance <= 100:
        return 5
    if distance <= 300:
        return 5 if vehicle.fuel_type in ["Diesel", "Electric"] else 4
    if distance <= 500:
        return 5 if vehicle.fuel_type == "Diesel" else 3
    return 5 if vehicle.fuel_type == "Diesel" else 2


def recommendation_for_vehicle(vehicle, passengers, budget, days, trip_type, luggage, distance):
    score = 0
    reasons = []

    if vehicle.seating_capacity >= passengers:
        score += 30
        reasons.append("Suitable for passengers")
    else:
        return 0, ["Insufficient seating capacity"]

    total_rent = vehicle.price_per_day * days
    if total_rent <= budget:
        score += 25
        reasons.append("Within budget")
    elif total_rent <= budget * 1.15:
        score += 12
        reasons.append("Slightly above budget")
    else:
        reasons.append("Above budget")

    trip_points = trip_type_score(vehicle.vehicle_type, trip_type)
    score += trip_points
    if trip_points == 20:
        reasons.append("Good for " + trip_type.lower() + " travel")

    luggage_points = luggage_score(vehicle.luggage_capacity, luggage)
    score += luggage_points
    if luggage_points == 10:
        reasons.append("Enough luggage capacity")

    health_points = round(vehicle.health_score() / 10)
    score += health_points
    if vehicle.health_score() >= 85:
        reasons.append("Good vehicle health")

    dist_points = distance_score(vehicle, distance)
    score += dist_points
    if dist_points >= 4:
        reasons.append("Suitable for travel distance")

    return min(score, 100), reasons


def smart_recommendation():
    available = [v for v in vehicles if v.status == "Available"]
    if not available:
        print("No available vehicles.")
        return

    print("\nSMART TRIP VEHICLE RECOMMENDATION")
    start = input_text("Starting location: ")
    destination = input_text("Destination: ")
    passengers = input_int("Number of passengers: ", 1)
    budget = input_float("Maximum budget: ₹", 1)
    days = input_int("Rental duration (days): ", 1)
    trip_type = input_text("Trip type (City/Highway/Off-road): ").title()
    if trip_type not in ["City", "Highway", "Off-road"]:
        trip_type = "City"
    luggage = input_text("Luggage level (Low/Medium/High): ").title()
    if luggage not in ["Low", "Medium", "High"]:
        luggage = "Medium"
    distance = input_float("Approximate travel distance (km): ", 1)

    results = []
    for vehicle in available:
        score, reasons = recommendation_for_vehicle(
            vehicle, passengers, budget, days, trip_type, luggage, distance
        )
        if score > 0:
            results.append((score, vehicle, reasons))

    results.sort(key=lambda item: item[0], reverse=True)

    print("\nTrip:", start, "to", destination)
    print("\nTOP 3 RECOMMENDED VEHICLES")
    for index, item in enumerate(results[:3], 1):
        score, vehicle, reasons = item
        print("\n", index, ".", vehicle.name())
        print("Vehicle Type       :", vehicle.vehicle_type)
        print("Rental Price       : ₹", vehicle.price_per_day, "/day")
        print("Suitability Score  :", score, "%")
        print("Vehicle Health     :", vehicle.health_score(), "/100")
        print("Reasons:")
        for reason in reasons:
            print("-", reason)


def estimate_cost(vehicle, days, distance, budget=0):
    rental = vehicle.price_per_day * days
    fuel = distance * FUEL_COST.get(vehicle.fuel_type, 8)
    toll = (distance // 100) * 150
    extra = max(0, distance - 300) * 5
    discount = 0
    if days >= 7:
        discount = rental * 0.10
    total = rental + fuel + toll + extra - discount
    return {
        "rental": round(rental, 2),
        "fuel": round(fuel, 2),
        "toll": round(toll, 2),
        "extra": round(extra, 2),
        "discount": round(discount, 2),
        "total": round(total, 2)
    }


def trip_cost_estimation():
    available = [v for v in vehicles if v.status == "Available"]
    if not available:
        print("No available vehicles.")
        return

    view_vehicles()
    vehicle_id = input_int("Enter vehicle ID: ", 1)
    vehicle = find_vehicle(vehicle_id)
    if vehicle is None or vehicle.status != "Available":
        print("Vehicle is not available.")
        return

    days = input_int("Rental duration: ", 1)
    distance = input_float("Distance (km): ", 1)
    budget = input_float("Your budget: ₹", 1)

    cost = estimate_cost(vehicle, days, distance, budget)
    print("\nTRIP COST ESTIMATION")
    print("Rental Cost      : ₹", cost["rental"])
    print("Fuel Estimate    : ₹", cost["fuel"])
    print("Toll Estimate    : ₹", cost["toll"])
    print("Extra Charge     : ₹", cost["extra"])
    print("Discount         : ₹", cost["discount"])
    print("-" * 30)
    print("Estimated Total  : ₹", cost["total"])

    if cost["total"] > budget:
        print("WARNING: Estimated trip cost exceeds your budget.")
    else:
        print("Trip is within your budget.")


def vehicle_health_monitor():
    print("\nVEHICLE HEALTH MONITOR")
    for vehicle in vehicles:
        score = vehicle.health_score()
        print("\n", vehicle.name(), "-", score, "/100")
        print("Engine :", vehicle.engine)
        print("Brakes :", vehicle.brakes)
        print("Tyres  :", vehicle.tyres)
        print("General:", vehicle.general_condition)
        print("Service:", vehicle.last_service, "to", vehicle.next_service)
        if score < 70:
            print("Status : Maintenance Required")
        else:
            print("Status : Good")


def book_vehicle():
    customer = select_customer()
    if customer is None:
        return

    available = [v for v in vehicles if v.status == "Available"]
    if not available:
        print("No available vehicles.")
        return

    for vehicle in available:
        print(vehicle.vehicle_id, "-", vehicle.name(), "- ₹", vehicle.price_per_day, "/day",
              "- Health:", vehicle.health_score())

    vehicle_id = input_int("Enter vehicle ID: ", 1)
    vehicle = find_vehicle(vehicle_id)
    if vehicle is None or vehicle.status != "Available":
        print("Vehicle is not available.")
        return

    days = input_int("Rental days: ", 1)
    distance = input_float("Distance (km): ", 1)
    budget = input_float("Budget: ₹", 1)
    cost = estimate_cost(vehicle, days, distance, budget)

    print("\nVehicle:", vehicle.name())
    print("Rental duration:", days)
    print("Estimated cost: ₹", cost["total"])
    print("Vehicle health:", vehicle.health_score())

    confirm = input("Confirm booking? (yes/no): ").lower()
    if confirm != "yes":
        print("Booking cancelled.")
        return

    booking_id = len(bookings) + 1
    booking = {
        "booking_id": booking_id,
        "customer_id": customer.customer_id,
        "vehicle_id": vehicle.vehicle_id,
        "rental_days": days,
        "distance": distance,
        "estimated_amount": cost["total"],
        "booking_status": "Confirmed",
        "suitability_score": 0
    }
    bookings.append(booking)
    vehicle.status = "Rented"
    print("Booking successful. Booking ID:", booking_id)


def payment():
    if not bookings:
        print("No bookings found.")
        return

    for booking in bookings:
        print(booking["booking_id"], "- Customer:", booking["customer_id"],
              "- Amount: ₹", booking["estimated_amount"],
              "-", booking["booking_status"])

    booking_id = input_int("Enter booking ID: ", 1)
    booking = find_booking(booking_id)
    if booking is None:
        print("Booking not found.")
        return

    payment_id = len(payments) + 1
    print("1. Paid")
    print("2. Pending")
    print("3. Failed")
    choice = input_int("Payment status: ", 1, 3)
    status = ["Paid", "Pending", "Failed"][choice - 1]

    payments.append({
        "payment_id": payment_id,
        "booking_id": booking_id,
        "customer_id": booking["customer_id"],
        "amount": booking["estimated_amount"],
        "payment_status": status
    })
    print("Payment recorded successfully.")


def return_vehicle():
    active = [b for b in bookings if b["booking_status"] == "Confirmed"]
    if not active:
        print("No active bookings.")
        return

    for booking in active:
        print("Booking:", booking["booking_id"],
              "Vehicle:", find_vehicle(booking["vehicle_id"]).name(),
              "Agreed days:", booking["rental_days"])

    booking_id = input_int("Booking ID: ", 1)
    booking = find_booking(booking_id)
    if booking is None or booking["booking_status"] != "Confirmed":
        print("Active booking not found.")
        return

    actual_days = input_int("Actual rental days: ", 1)
    late_days = max(0, actual_days - booking["rental_days"])
    penalty = late_days * 500
    final_amount = booking["estimated_amount"] + penalty

    vehicle = find_vehicle(booking["vehicle_id"])
    vehicle.status = "Available"
    booking["booking_status"] = "Returned"

    print("\nRETURN SUMMARY")
    print("Original amount :", "₹", booking["estimated_amount"])
    print("Late days      :", late_days)
    print("Late penalty   :", "₹", penalty)
    print("Final amount   :", "₹", final_amount)
    print("Vehicle is now Available.")


def customer_review():
    returned = [b for b in bookings if b["booking_status"] == "Returned"]
    if not returned:
        print("No returned bookings available for review.")
        return

    booking_id = input_int("Enter returned booking ID: ", 1)
    booking = find_booking(booking_id)
    if booking is None or booking["booking_status"] != "Returned":
        print("Returned booking not found.")
        return

    rating = input_int("Rating (1-5): ", 1, 5)
    feedback = input_text("Feedback: ")

    reviews.append({
        "booking_id": booking_id,
        "customer_id": booking["customer_id"],
        "vehicle_id": booking["vehicle_id"],
        "rating": rating,
        "feedback": feedback
    })
    print("Review saved successfully.")

    vehicle_id = booking["vehicle_id"]
    ratings = [r["rating"] for r in reviews if r["vehicle_id"] == vehicle_id]
    print("Average vehicle rating:", round(sum(ratings) / len(ratings), 2), "/5")


def eco_trip_advisor():
    available = [v for v in vehicles if v.status == "Available"]
    if not available:
        print("No available vehicles.")
        return

    passengers = input_int("Number of passengers: ", 1)
    distance = input_float("Distance (km): ", 1)

    best = None
    best_emission = None

    print("\nECO TRIP ESTIMATES")
    for vehicle in available:
        emission = distance * EMISSION_FACTOR.get(vehicle.fuel_type, 0.21)
        per_person = emission / passengers
        print(vehicle.name(), "-", round(emission, 2), "kg CO2 estimate")
        if best_emission is None or per_person < best_emission:
            best_emission = per_person
            best = vehicle

    print("\nGreener Recommendation:", best.name())
    print("Fuel type:", best.fuel_type)
    print("Estimated impact per passenger:", round(best_emission, 2), "kg CO2")


def best_value_vehicle():
    available = [v for v in vehicles if v.status == "Available"]
    if not available:
        print("No available vehicles.")
        return

    best = None
    best_score = -1

    for vehicle in available:
        price_score = max(0, 30 - (vehicle.price_per_day / 100))
        health_score = vehicle.health_score() * 0.4
        seat_score = min(vehicle.seating_capacity * 3, 20)
        luggage_points = {"Low": 5, "Medium": 8, "High": 10}
        luggage_score_value = luggage_points.get(vehicle.luggage_capacity, 5)

        score = price_score + health_score + seat_score + luggage_score_value
        if score > best_score:
            best_score = score
            best = vehicle

    print("\nBEST VALUE VEHICLE")
    print("Vehicle:", best.name())
    print("Price/day: ₹", best.price_per_day)
    print("Health:", best.health_score(), "/100")
    print("Seats:", best.seating_capacity)
    print("Luggage:", best.luggage_capacity)
    print("Value score:", round(best_score, 2))


def maintenance_alerts():
    print("\nMAINTENANCE ALERTS")
    found = False
    today = datetime.now().date()

    for vehicle in vehicles:
        needs = vehicle.health_score() < 70 or vehicle.status == "Maintenance"
        try:
            service_date = datetime.strptime(vehicle.next_service, "%Y-%m-%d").date()
            if service_date <= today:
                needs = True
        except ValueError:
            pass

        if needs:
            found = True
            print(vehicle.name(),
                  "- Health:", vehicle.health_score(),
                  "- Status:", vehicle.status,
                  "- Next service:", vehicle.next_service)

    if not found:
        print("No maintenance alerts.")


def average_rating():
    if not reviews:
        return 0
    return round(sum(r["rating"] for r in reviews) / len(reviews), 2)


def admin_analytics():
    available = sum(1 for v in vehicles if v.status == "Available")
    rented = sum(1 for v in vehicles if v.status == "Rented")
    maintenance = sum(1 for v in vehicles if v.status == "Maintenance")

    revenue = 0
    for payment_record in payments:
        if payment_record["payment_status"] == "Paid":
            revenue += payment_record["amount"]

    print("\nADMIN ANALYTICS")
    print("Total vehicles          :", len(vehicles))
    print("Available vehicles      :", available)
    print("Rented vehicles         :", rented)
    print("Maintenance vehicles    :", maintenance)
    print("Total customers         :", len(customers))
    print("Total bookings          :", len(bookings))
    print("Total revenue           : ₹", round(revenue, 2))
    print("Average vehicle rating  :", average_rating(), "/5")

    count = 0
    for vehicle in vehicles:
        if vehicle.health_score() < 70 or vehicle.status == "Maintenance":
            count += 1
    print("Vehicles needing service:", count)


def run():
    initialize_sample_data()

    while True:
        print("\n" + "=" * 50)
        print("                 SMART RIDE")
        print("      SMART VEHICLE RENTAL SYSTEM")
        print("=" * 50)
        print("1. Customer Registration")
        print("2. View Customers")
        print("3. Vehicle Management")
        print("4. Smart Trip Recommendation")
        print("5. Trip Cost Estimation")
        print("6. Vehicle Health Monitor")
        print("7. Book Vehicle")
        print("8. Payment")
        print("9. Return Vehicle")
        print("10. Customer Review")
        print("11. Eco Trip Advisor")
        print("12. Best Value Vehicle")
        print("13. Maintenance Alerts")
        print("14. Admin Analytics")
        print("15. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid menu number.")
            continue

        if choice == 1:
            register_customer()
        elif choice == 2:
            view_customers()
        elif choice == 3:
            vehicle_management()
        elif choice == 4:
            smart_recommendation()
        elif choice == 5:
            trip_cost_estimation()
        elif choice == 6:
            vehicle_health_monitor()
        elif choice == 7:
            book_vehicle()
        elif choice == 8:
            payment()
        elif choice == 9:
            return_vehicle()
        elif choice == 10:
            customer_review()
        elif choice == 11:
            eco_trip_advisor()
        elif choice == 12:
            best_value_vehicle()
        elif choice == 13:
            maintenance_alerts()
        elif choice == 14:
            admin_analytics()
        elif choice == 15:
            print("Thank you for using SmartRide!")
            break
        else:
            print("Invalid choice. Please select 1-15.")
