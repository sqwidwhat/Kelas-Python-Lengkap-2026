#baris  baru(\n)
print("Halo \nAndika")

#memberikan tab(\t)
print("Halo \tAndika")

#string formating menggunakan operator modulo
nama = "Andika"
ipk = 4
print("Nama dia adalah %s"%(nama))
print("Nama dia adalah %r"%(nama))

#modulo d untuk tipe data int
print("Andika memiliki ipk %d"%(ipk))
print("%s memiliki ipk %d"%(nama, ipk))

#modulo width untuk float
print("%s memiliki ipk %1.3f"%(nama, ipk))

#menggunakan .format
nilai_andi = 50.123
nilai_ani = 70
print("nilai ulangan Andi adalah {} dan Ani adalah {}".format(nilai_andi, nilai_ani))

#menggunakan index
print("nilai ulangan Andi adalah {1} dan Ani adalah {0}".format(nilai_andi, nilai_ani))

#menggunakan keyword
print("nilai ulangan Andi adalah {a} dan Ani adalah {a}".format(a= nilai_andi, b = nilai_ani))

#tipe data float
print("nilai ulangan Andi adalah {a:3.2f} dan Ani adalah {b}".format(a= nilai_andi, b = nilai_ani))

#fstring
print(f"{nama} memiliki ipk {ipk}")

#fstring Float
print(f"{nama} memiliki ipk {ipk:3.3f}")