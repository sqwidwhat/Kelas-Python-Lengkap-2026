print("PERHITUNGAN BMI (BODY MASS INDEX)")
print("---------------------------------")

berat_badan = float(input("Masukkan berat badan anda (kilogram): "))

tinggi_badan = float(input("Masukkan tinggi badan anda (meter): "))

bmi = berat_badan / (tinggi_badan ** 2)

berat_badan_ideal = dict()
berat_badan_ideal['bawah'] = 18.5 * (tinggi_badan ** 2)
berat_badan_ideal['atas'] = 25 * (tinggi_badan ** 2)

if bmi < 18.5:
    kategori = "Anda kekurangan berat badan"
elif bmi < 25:
    kategori = "Nilai BMI anda normal"
elif bmi < 30:
    kategori = "Anda kelebihan berat badan"
else:
    kategori = "Anda mengalami obesitas"

print(f"Nilai BMI anda adalah {bmi:.2f} kg/m^2")
print(kategori)
print(
    "Berat badan ideal anda adalah dalam rentang "
    f"{berat_badan_ideal['bawah']:.2f} kg- "
    f"{berat_badan_ideal['atas']:.2f} kg"
)

print("Terima kasih sudah menggunakan program ini :)")