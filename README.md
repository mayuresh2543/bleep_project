# Vehicle Rental Management System

A simple Python OOP console application for managing vehicle rentals and returns.

## Features

- Add vehicles
- Rent vehicles
- Process vehicle returns
- Calculate rental charges
- Save rental records to CSV files (`data/vehicles.csv` and `data/rentals.csv`)

## OOP Concepts Used

| Concept | Implementation |
| --- | --- |
| **Classes & Objects** | `Vehicle`, `Car`, `Rental`, `RentalSystem` |
| **Encapsulation** | Protected attributes (`_vehicle_id`, `_brand`, `_daily_rate`, `_available`, `_seats`) with getter and setter methods |
| **Inheritance** | `Car` inherits from `Vehicle` |
| **Abstraction** | `Vehicle(ABC)` in `models.py` with abstract method `calculate_charge(days)` |
| **File Handling** | `RentalSystem` in `rental_system.py` reads and writes `data/vehicles.csv` and `data/rentals.csv` using `csv` |
| **Exception Handling** | Handles `ValueError`, `FileNotFoundError`, `OSError`, and `IndexError` |

## Project Structure

```text
bleep_project/
├── main.py             # Console menu
├── models.py           # Vehicle, Car, Rental classes
├── rental_system.py    # Rental logic and CSV file handling
├── data/
│   ├── vehicles.csv
│   └── rentals.csv
├── images/             # Console output screenshots
└── README.md
```

## How to Run

```bash
python main.py
```

## Screenshots

### Menu
![Menu](images/1_menu.png)

### Add Vehicle
![Add Vehicle](images/2_add_vehicle.png)

### Rent Vehicle
![Rent Vehicle](images/3_rent_vehicle.png)

### Return Vehicle
![Return Vehicle](images/4_return_vehicle.png)

### Calculate Rental Charge
![Calculate Rental Charge](images/5_calculate_charge.png)

### Save Records
![Save Records](images/6_save_records.png)
