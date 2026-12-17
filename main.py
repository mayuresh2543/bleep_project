from rental_system import RentalSystem


def main():
    system = RentalSystem()

    while True:
        print("\n=== Vehicle Rental System ===")
        print("1. Add Vehicle")
        print("2. Rent Vehicle")
        print("3. Return Vehicle")
        print("4. Calculate Rental Charge")
        print("5. Save Records")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                system.add_vehicle()
            elif choice == "2":
                system.rent_vehicle()
            elif choice == "3":
                system.return_vehicle()
            elif choice == "4":
                system.show_charge()
            elif choice == "5":
                system.save_data()
            elif choice == "0":
                system.save_data()
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
