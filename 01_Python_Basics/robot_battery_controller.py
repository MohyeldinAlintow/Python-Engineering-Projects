def check_battery(voltage):

    if voltage > 20:
        return "Battery OK"

    elif voltage >= 10:
        return "Battery Warning"

    else:
        return "Charge Battery"


battery_levels = [25, 18, 5, 30]

for battery in battery_levels:
    result = check_battery(battery)
    print(battery, "V:", result)