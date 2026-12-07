import json
with open("expense.json", "r") as file:
    expenses = json.load(file)
while True:
    print("=====Expense Tracker=====")
    print("1. Add Expense")
    print("2. Show Expenses")
    print("3. Delete Expense")
    print("4. Show Total")
    print("5. Exit")
    choose = input("choose an option:")

    if choose == "1":
        print("Add expense selected")
        expense_name = input("add your expense name:").strip()
        expense = input("add your expense:").strip()
        n_expense = {
            "name" : expense_name,
            "expense": expense
        }
        if not expense_name or not expense:
            print("Please enter both name and amount!")
        else:
            expenses.append(n_expense)
            with open("expense.json" , "w") as file:
                json.dump(expenses, file, indent=4)
    elif choose == "2":
        print("Show Expenses selected")
        if not expenses:
            print("No expenses found!")
        else:
            for number , expense in enumerate(expenses, start=1):
                print(f"{number} . {expense['name']} - {expense['expense']}")

    elif choose == "3":
        print("Delete Expense selected")
        if not expenses:
            print("No expenses found!")
        else:
            for number , expense in enumerate(expenses, start=1):
                print(f"{number} . {expense['name']} - {expense['expense']}")
            try:
                delete_number = int(input("choose an number for deleted:"))
                if 1 <= delete_number <= len(expenses):
                    expenses.pop(delete_number - 1)

                    with open("expense.json", "w") as file:
                        json.dump(expenses, file, indent=4)

                    print("Expense deleted successfully!")
                else:
                    print("Invalid expense number!")
            except ValueError:
                print("please enter a number")
            except IndexError:
                print("expense number does not exist")
    elif choose == "4":
        print("show total selected")
        if not expenses:
            print("No expenses found!")
        else:
            total = 0
            for expense in expenses:
                total += float(expense["expense"])
            print(total)
    elif choose == "5":
        break