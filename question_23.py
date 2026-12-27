weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))
if weight <= 0 or not 0 < height < 3:  # 170 means the height was typed in cm
    raise SystemExit("Weight must be above 0 and height must be in meters, like 1.70")
bmi = weight / (height * height)
print(f"Your BMI is: {bmi:.2f}")
if bmi < 18.0:
    print("Underweight")
elif bmi < 25.0:
    print("Normal")
elif bmi < 30.0:
    print("Over Weight")
else:
    print("Obese")
