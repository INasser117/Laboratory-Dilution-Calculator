"""Calculate a dilution from a stock solution."""

from decimal import Decimal, DecimalException, InvalidOperation


def read_valid_inputs():
    """Keep asking until the three inputs describe a valid dilution."""
    while True:
        try:
            stock_concentration = Decimal(input("Initial stock concentration (C1): "))
            desired_concentration = Decimal(input("Desired concentration (C2): "))
            final_volume = Decimal(input("Final volume (V2): "))
        except InvalidOperation:
            print("Error: Enter valid numbers for all inputs.\n")
            continue

        values = (stock_concentration, desired_concentration, final_volume)
        if not all(value.is_finite() for value in values):
            print("Error: All input values must be finite numbers.\n")
            continue
        if any(value <= 0 for value in values):
            print("Error: All input values must be greater than zero.\n")
            continue
        if stock_concentration <= desired_concentration:
            print(
                "Error: Initial concentration (C1) must be greater than "
                "desired concentration (C2).\n"
            )
            continue

        return stock_concentration, desired_concentration, final_volume


def ask_to_repeat():
    """Return whether the user wants another calculation."""
    while True:
        answer = input("Calculate another dilution? (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            print()
            return True
        if answer in ("no", "n"):
            return False
        print("Please enter yes or no.")


def main():
    print("Laboratory Dilution Calculator")
    print("Use the same concentration unit for C1 and C2.")
    print("Results use the same volume unit as V2.\n")

    while True:
        stock_concentration, desired_concentration, final_volume = read_valid_inputs()

        try:
            stock_volume = (desired_concentration * final_volume) / stock_concentration
            solvent_volume = final_volume - stock_volume
        except DecimalException:
            print("Error: Values are outside the supported calculation range.\n")
            continue
        if stock_volume <= 0 or solvent_volume <= 0:
            print("Error: Values cannot be calculated accurately at this precision.\n")
            continue

        print(f"\nStock solution volume (V1): {stock_volume}")
        print(f"Solvent volume: {solvent_volume}")
        print("Volumes are in the same unit as V2.\n")

        if not ask_to_repeat():
            print("Goodbye.")
            return


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        print("\nInput ended. Exiting.")
