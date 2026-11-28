def calculate_fee(vehicle_type,hours):
    rates={"two wheeler":20,"four wheeler":50,"heavy vehicle":100}
    key=vehicle_type.lower()
    if key not in rates:
        raise ValueError("Invalid vehicle type")
    if hours<0:
        raise ValueError("hours cannot be negative")
    return rates[key]*hours
vehicle_number=input("enter vehicle number:")
vehicle_type=input("enter vehicle type:")
hours=float(input("enter hours parked:"))
fee=calculate_fee(vehicle_type,hours)
print("vehicle number:",vehicle_number)
print("vehicle type:",vehicle_type)
print("hours parked:",hours)
print("parking fee:",fee)

