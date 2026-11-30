expenses = {
    'Food' : [23, 45, 65],
    'Utilities' : [32, 42, 43],
    'Entertainment' : [12, 22, 10],
    'Transportation' : [10, 20, 30],
    'Healthcare' : [30, 40, 50]
}

end = 1
print("The current expenses list are as follows:")
for y in expenses:
    print(f"{y}: {expenses.get(y)}")

while end:
    command = input("Insert command (ADD|TOTAL|AVG|END): ")
    if "add " in command[0:4].lower():
        x = [_.strip() for _ in command[4:].split(' ')]
        if x[0].capitalize() in expenses:
            expenses[x[0].capitalize()].append(int(x[1]))
            print(f"Current {x[0].lower()} expenses are: {expenses[x[0].capitalize()]}")
        else:
            print("Category unavailable")
    elif "total " in command[0:6].lower():
        if command[6:].capitalize() in expenses:
            total = 0
            for i in expenses[command[6:].capitalize()]:
                total += i
            print(f"The total expenses of {command[6:].lower()} is ${total}")
        else:
            print("Category unavailable")
    elif command.lower() == "avg":
        for i in expenses:
            avg = 0
            avg = sum(expenses.get(i)) / len(expenses.get(i))
            print(f"The average expense of {i.lower()} is ${avg:.2f}")
    elif command.lower() == "end":
        print("The current expenses list are as follows:")
        for _ in expenses:
            print(f"{_}: {expenses.get(_)}")
        end -= 1
    else:
        print("Invalid input. Please use ADD, TOTAL, or AVG followed by the category and expense")