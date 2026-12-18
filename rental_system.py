import csv
from models import Car, Rental


class RentalSystem:
    def __init__(self, vehicles_file="data/vehicles.csv", rentals_file="data/rentals.csv"):
        self.vehicles_file = vehicles_file
        self.rentals_file = rentals_file
        self.vehicles = []
        self.rentals = []
        self.load_data()

    def load_data(self):
        try:
            with open(self.vehicles_file, "r", newline="") as f:
                reader = csv.reader(f)
                next(reader, None)  # skip header
                for row in reader:
                    car = Car(row[0], row[1], float(row[2]), int(row[3]), row[4] == "True")
                    self.vehicles.append(car)
        except FileNotFoundError:
            pass
        except (OSError, ValueError, IndexError) as e:
            print("Error loading vehicles:", e)

        try:
            with open(self.rentals_file, "r", newline="") as f:
                reader = csv.reader(f)
                next(reader, None)  # skip header
                for row in reader:
                    rental = Rental(row[0], row[1], row[2], int(row[3]), float(row[4]), row[5])
                    self.rentals.append(rental)
        except FileNotFoundError:
            pass
        except (OSError, ValueError, IndexError) as e:
            print("Error loading rentals:", e)

    def save_data(self):
        try:
            with open(self.vehicles_file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["vehicle_id", "brand", "daily_rate", "seats", "available"])
                for v in self.vehicles:
                    writer.writerow([
                        v.get_vehicle_id(),
                        v.get_brand(),
                        v.get_daily_rate(),
                        v.get_seats(),
                        v.is_available(),
                    ])

            with open(self.rentals_file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["rental_id", "vehicle_id", "customer_name", "days", "total_charge", "status"])
                for r in self.rentals:
                    writer.writerow([
                        r.rental_id,
                        r.vehicle_id,
                        r.customer_name,
                        r.days,
                        f"{r.total_charge:.2f}",
                        r.status,
                    ])
            print("Records saved.")
        except OSError as e:
            print("Error saving files:", e)

    def find_vehicle(self, vehicle_id):
        vehicle_id = vehicle_id.strip().upper()
        for v in self.vehicles:
            if v.get_vehicle_id() == vehicle_id:
                return v
        raise ValueError("Vehicle not found.")

    def add_vehicle(self):
        vid = input("Vehicle ID: ")
        if any(v.get_vehicle_id() == vid.strip().upper() for v in self.vehicles):
            raise ValueError("Vehicle ID already exists.")
        brand = input("Brand: ")
        rate = float(input("Daily rate: "))
        seats = int(input("Seats: "))
        car = Car(vid, brand, rate, seats)
        self.vehicles.append(car)
        print("Vehicle added:", car)

    def rent_vehicle(self):
        available = [v for v in self.vehicles if v.is_available()]
        if not available:
            print("No vehicles available.")
            return

        print("\nAvailable Vehicles:")
        for v in available:
            print(v)

        vid = input("Vehicle ID to rent: ")
        vehicle = self.find_vehicle(vid)
        if not vehicle.is_available():
            raise ValueError("Vehicle is already rented.")

        name = input("Customer name: ")
        days = int(input("Number of days: "))
        total = vehicle.calculate_charge(days)

        rental_id = f"R{len(self.rentals) + 1:03d}"
        rental = Rental(rental_id, vehicle.get_vehicle_id(), name, days, total)
        vehicle.set_available(False)
        self.rentals.append(rental)
        print("Rental created:", rental)

    def return_vehicle(self):
        active = [r for r in self.rentals if r.status == "Active"]
        if not active:
            print("No active rentals.")
            return

        print("\nActive Rentals:")
        for r in active:
            print(r)

        rid = input("Rental ID to return: ").strip().upper()
        for r in active:
            if r.rental_id == rid:
                vehicle = self.find_vehicle(r.vehicle_id)
                vehicle.set_available(True)
                r.status = "Returned"
                print("Vehicle returned. Total charge: Rs. " + f"{r.total_charge:.2f}")
                return
        raise ValueError("Active rental not found.")

    def show_charge(self):
        if not self.vehicles:
            print("No vehicles found.")
            return

        print("\nVehicles:")
        for v in self.vehicles:
            print(v)

        vid = input("Vehicle ID: ")
        days = int(input("Number of days: "))
        vehicle = self.find_vehicle(vid)
        total = vehicle.calculate_charge(days)
        print(f"Rental charge for {days} days: Rs. {total:.2f}")
