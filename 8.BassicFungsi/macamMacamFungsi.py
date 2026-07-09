#fungsi dengan operator
def jenis_angka(angka):
    return angka %2 == 0
var = jenis_angka(2)
print(f"Jenis Angka: {var}")

#fungsi kondisional
def ganjilGenap(angka):
    if angka % 2 == 0:
        print(f"{angka} adalah genap")
    else:
        print(f"{angka} adalah ganjil")
ganjilGenap(3)

#fungsi perulangan
def hitungVokal(huruf):
    total = 0
    for item in huruf:
        if item in 'aiueoAIUEO':
            total += 1
    return total

var = hitungVokal('Keamana')
print(var)

#fungsi didalam fungsi
def luasPersegiPanjnga(p, l):
    def cekP(p):
        return p > 0
    def cekL(l):
        return l > 0
    
    if cekP(p) and cekL(l):
        return p * l
    else:
        print("Panjang atau lebar salah")

var = luasPersegiPanjnga(2,3)
print(var)

#fungsi rekursif
def faktorial(num):
    if num == 0:
        return 1
    else:
        return num * faktorial(num - 1)
    
var5 = faktorial(5)
print(f"Faktorial: {var5}")