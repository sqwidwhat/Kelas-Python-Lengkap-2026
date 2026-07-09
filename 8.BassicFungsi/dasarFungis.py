#Membuat Fungsi
def halo():
    print("Halo")
halo()

#return mengembalikan nilai
def halo2():
    return "Hai"
halo2()
#bisa dimasukin variabel
var = halo2()
print(var)

#dockstring (dokumentasi)
def angka():
    """Fungsi ini untuk menyimpan nilai"""
    return 5
help(angka)

