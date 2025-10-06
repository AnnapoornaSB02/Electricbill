def calculate_bill(units):
    rate_per_unit = 25
    total = units * rate_per_unit
    return total

def main():
    try:
        units = float(input("Enter number of electricity units consumed: "))
        total_bill = calculate_bill(units)
        print(f"Total Electricity Bill: ₹{total_bill:.2f}")
    except ValueError:
        print("Please enter a valid number.")

if _name_ == "_main_":
    main()
