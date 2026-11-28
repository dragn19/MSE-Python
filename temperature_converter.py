temperature = input("Insert the temperature: ")
temptype = temperature[0]
if temptype == "C":
    converted = float(temperature[1:]) * 9/5 + 32    
    print(f"F{converted:.2f}")
elif temptype == "F":
    converted = (float(temperature[1:]) - 32) * 5/9
    print(f"C{converted:.2f}")
else:
    print("Invalid input. please enter the tmeperature with the correct 'C' or 'F' prefix")   