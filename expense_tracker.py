# Real-life exercise: Student Expense Tracker

def read_amount(message):
    while True:
        try:
            value = int(input(message))
            if value >= 0:
                return value
            print("Please enter zero or a positive number.")
        except ValueError:
            print("Please enter a whole number.")


def main():
    print("Student Expense Tracker")
    budget = read_amount("Enter weekly budget (INR): ")
    count = read_amount("How many expenses? ")
    expenses = []
    for number in range(1, count + 1):
        name = input(f"Expense {number} name: ").strip() or "Other"
        amount = read_amount("Amount (INR): ")
        expenses.append((name, amount))

    print("\n--- Weekly summary ---")
    total = 0
    for name, amount in expenses:
        print(f"{name}: INR {amount}")
        total += amount
    print(f"Total spent: INR {total}")
    balance = budget - total
    if balance > 0:
        print(f"Remaining budget: INR {balance}")
    elif balance == 0:
        print("You spent exactly your budget.")
    else:
        print(f"Budget exceeded by: INR {-balance}")


if __name__ == "__main__":
    main()
