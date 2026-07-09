#parameter
def halo(nama, nama2):
    print(f"hai {nama} dan {nama2}")

def luasPersegi(sisi):
    print(f"Luas persegi: {sisi} * {sisi} = {sisi*sisi}")

def luasPersegi2(sisi):
    luas = sisi * sisi
    return luas

#argument 
halo(nama = "Joko", nama2 = "Susi")
halo("Joko", "Susi")#harus sesuai banyak parameter 
luasPersegi(4)
luasPersegi(5)
var = luasPersegi2(8)
print(f"Luas: {var}")

#default parameter (tidak memberikan parameter)
def luasPersegi3(sisi = 0):
    luas = sisi * sisi
    return luas
var2 = luasPersegi3()
print(f"Luas: {var2}")