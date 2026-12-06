weight = float(input("Insert your weight in kilogram: "))
height = float(input("Insert your height in meter: "))
bmi = weight / (height ** 2)
if bmi < 18.5:
    classification = "Underweight"
elif 18.5 <= bmi < 25:
    classification = "Normal"
elif 25 <= bmi < 30:
    classification = "Overweight"
else:
    classification = "Obese"
print(f"Your BMI is {bmi:.2f}")
print(f"You are {classification}")