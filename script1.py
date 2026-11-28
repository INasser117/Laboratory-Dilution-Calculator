def calculate_dilution(c1, c2, v2):
    v1 = (c2 * v2) / c1
    solvent = v2 - v1
    print("Required stock solution:", round(v1, 2))
    print("Required solvent:", round(solvent, 2))


print("=== Laboratory Dilution Calculator ===")

while True:
    c1 = float(input("Enter initial concentration (C1): "))
    c2 = float(input("Enter desired concentration (C2): "))
    v2 = float(input("Enter final volume (V2): "))

    if c1 <= 0 or c2 <= 0 or v2 <= 0:
        print("Error: All input values must be greater than zero")
    elif c1 <= c2:
        print("Error: Initial concentration (C1) must be greater than desired concentration (C2)")
    else:
        calculate_dilution(c1, c2, v2)
        repeat = input("Perform another calculation? (yes/no): ")
        if repeat.lower() != "yes":
            print("Thank you for using the dilution calculator")
            break