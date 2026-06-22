print("=== Motor Power Calculator ===")

voltage = float(input("Enter motor voltage (V): "))
current = float(input("Enter motor current (A): "))

power = voltage * current

print("-----------------------------")
print("Motor Power =", power, "Watts")
print("-----------------------------")