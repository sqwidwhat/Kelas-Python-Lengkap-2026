#while
x = 5
while x > 0:
    print("hai")
    x -= 1

print("")

x = 5
while x > 0:
    print("hai")
    x -= 1
else:
    print("selesai")

print("")

#Pass (tidak melakukan apapun didalam perulangan)
var = []
for i in range(1, 6):
    var.append(i)

for i in var:
    #kalau kosong error
    pass

for i in var:
    if i == 2:
        pass
    else:
        print(i)

print("")

#continue (tidak akan mengeksekusi kode yang ada dibawah continue)
for i in var:
    if i == 2:
        continue
    print(i)

print("")

#break (menghentikan perulangan)
for i in var:
    if i == 2:
        break
    print(i)

print("")

x = 5
while True:
    print("hei")
    x -= 1
    if x == 0:
        break

print("")

x = 10
while x != 9:
    print(x)
    x -= 1