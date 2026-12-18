from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, vehicle_id, brand, daily_rate, available=True):
        self._vehicle_id = vehicle_id.strip().upper()
        self._brand = brand.strip()
        self._daily_rate = 0.0
        self.set_daily_rate(daily_rate)
        self._available = available

    def get_vehicle_id(self):
        return self._vehicle_id

    def get_brand(self):
        return self._brand

    def get_daily_rate(self):
        return self._daily_rate

    def set_daily_rate(self, rate):
        rate = float(rate)
        if rate <= 0:
            raise ValueError("Daily rate must be greater than 0.")
        self._daily_rate = rate

    def is_available(self):
        return self._available

    def set_available(self, status):
        self._available = bool(status)

    @abstractmethod
    def calculate_charge(self, days):
        pass


class Car(Vehicle):
    def __init__(self, vehicle_id, brand, daily_rate, seats=5, available=True):
        super().__init__(vehicle_id, brand, daily_rate, available)
        self._seats = int(seats)

    def get_seats(self):
        return self._seats

    def calculate_charge(self, days):
        if days <= 0:
            raise ValueError("Days must be greater than 0.")
        return self._daily_rate * days

    def __str__(self):
        status = "Available" if self._available else "Rented"
        return f"{self._vehicle_id} | {self._brand} | {self._seats} seats | Rs. {self._daily_rate:.2f}/day | {status}"


class Rental:
    def __init__(self, rental_id, vehicle_id, customer_name, days, total_charge, status="Active"):
        self.rental_id = rental_id
        self.vehicle_id = vehicle_id
        self.customer_name = customer_name
        self.days = int(days)
        self.total_charge = float(total_charge)
        self.status = status

    def __str__(self):
        return (
            f"{self.rental_id} | Vehicle: {self.vehicle_id} | Customer: {self.customer_name} | "
            f"Days: {self.days} | Total: Rs. {self.total_charge:.2f} | {self.status}"
        )
