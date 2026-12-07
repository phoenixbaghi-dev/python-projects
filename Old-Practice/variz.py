def budget_manager(initial_budget):
    budget = initial_budget

    def manager(action, amount=0):
        nonlocal budget

        if action == 'add':
            budget += amount
            print(f"income : {amount}. current budget: {budget}")

        elif action == 'spend':
            if amount > budget:
                print(
                    f"budget is not enough, amount is {amount}, but current budget is {budget}")
            else:
                budget -= amount
                print(f"spend : {amount}. current budget: {budget}")

        elif action == 'get':
            print(f"current budget: {budget}")
            return budget
        else:
            print("unvalid operation!")
    return manager


my_budget = budget_manager(1000)

my_budget('add', 500)
my_budget('spend', 300)
my_budget('get')
my_budget('spend', 1500)
