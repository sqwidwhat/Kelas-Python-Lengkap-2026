#sintaks perulangan
var = [1, 2, 3]
for i in var:
    print(i)

print("")

var2 = "Halo semua"
for i in var2:
    print(f"Karakter: {i}")

print("")

var3 = ("a", "m")
for i in var3:
    print(f"Karakter: {i}")

print("")

var4 = [0, 1, -2, 3, -4, 5, -6]
for i in var4:
    if i > 0:
        print(f"Ini bilangan positif: {i}")
    elif i < 0:
        print(f"Ini bilangan negatif: {i}")
    else:
        print(f"Ini adalah 0: {0}")

print("")

jumlah = 0
for i in var4:
    jumlah += i
    print(jumlah)

print("")

var5= [(1, 2), (3, 4)]
for (a, b) in var5:
    print(b)

print("")

var6 = {1 : "a", 2 : "b"}
for i in var6:
    print(i)

for i in var6.values():
    print(i)

for (a, b) in var6.items():
    print(f"Key {a}, Value {b}")

print("")

#enumerate (membrikan indeks pada saat melakukan perulangan)
var = ["a", "b", "c"]
for i, item in enumerate(var):
    print(f"Item ke-{i} adalah {item}")

print("")

#zip (menggabungkan dua objek iterabel yang panjanganya sama)
var1 = [1, 2, 3,]
for a, b in zip(var, var1):
    print(f"{a} dan {b}")

#range (urutan angka)
for i in range(5):
    print(i)

var = []
for item in range(21):
    var.append(item)
print(var)

x = [1, 2]
for i in x:
    print(x)