tb = int(input("Masukan tinggi badan anda: "))
bb = int(input("Masukan berat badan anda: "))

bmi = bb / (tb / 0.1)

if bmi >= 30:
    print(f"BMI = {bmi} ('obesitas')")
elif bmi >= 25:
    print(f"BMI = {bmi} ('kelebihan berat badan')")
elif bmi >= 18.5:
    print(f"BMI = {bmi} ('kelebihan berat badan')")
else:
    print(f"BMI = {bmi} ('berat badan kurang')")