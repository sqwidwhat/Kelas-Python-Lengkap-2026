tb = int(input("Masukan tinggi badan anda: "))
bb = int(input("Masukan berat badan anda: "))

bmi = bb / (tb / 100)**2

if bmi >= 30:
    print(f"BMI = {bmi:.2f} ('obesitas')")
elif bmi >= 25:
    print(f"BMI = {bmi:.2f} ('kelebihan berat badan')")
elif bmi >= 18.5:
    print(f"BMI = {bmi:.2f} ('Normal')")
else:
    print(f"BMI = {bmi:.2f} ('berat badan kurang')")