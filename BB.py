
monthly_income = float(input("Enter your monthly income: $"))
total_expenses = 0
expense_list = []

while True:
    expense_category = input("Enter expense category: ")
    expense_amount = float(input(f"Enter amount for {expense_category}: $"))

    expense_list.append((expense_category, expense_amount))

    total_expenses += expense_amount

    
    answer = input("Do you want to add another expense? (Y/N): ").strip().upper()
    if answer == "N":
        break


remaining_balance = monthly_income - total_expenses


print("\n----- Monthly Summary -----")
print(f"Total Income:      ${monthly_income:.2f}")
print(f"Total Expenses:    ${total_expenses:.2f}")
print(f"Remaining Balance: ${remaining_balance:.2f}")


if total_expenses > monthly_income:
    print(f"\nYou are OVER budget by: ${total_expenses - monthly_income:.2f}")
else:
    print(f"\nYou are UNDER budget! You can save: ${remaining_balance:.2f}")


print("\nExpenses by Category:")
for category, amount in expense_list:
    print(f" - {category}: ${amount:.2f}")

print("\nThank you for using Budget Buddy!")

