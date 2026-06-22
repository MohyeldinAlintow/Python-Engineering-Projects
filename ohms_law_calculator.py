print("Ohm's Law Calculator")

print("1 - Calculate Voltage")
print("2 - Calculate Current")
print("3 - Calculate Resistance")

choice = input("Choose option: ")

if choice == "1":
    current = float(input("Enter current (A): "))
    resistance = float(input("Enter resistance (Ohm): "))
    
    voltage = current * resistance
    
    print("Voltage =", voltage, "V")


elif choice == "2":
    voltage = float(input("Enter voltage (V): "))
    resistance = float(input("Enter resistance (Ohm): "))
    
    current = voltage / resistance
    
    print("Current =", current, "A")


elif choice == "3":
    voltage = float(input("Enter voltage (V): "))
    current = float(input("Enter current (A): "))
    
    resistance = voltage / current
    
    print("Resistance =", resistance, "Ohm")


else:
    print("Invalid option")