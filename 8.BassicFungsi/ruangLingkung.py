#variabel global
var = "ini adalah variabel global"
def contoh():
    print(var)

contoh()

#variabel lokal
def contoh2():
    var2 = "ini adalah varibel lokal"
    print(var2)

contoh2()

#variabel enclosed
def contoh3():
    var3 = "ini adalah varibel enclosed"
    def contoh4():
        print(var3)
    contoh4()

contoh3()

#keyword global
var2 = "ini adalah variabel var"
def contoh5():
    global var2
    var2 = "ini adalah var pertama dalam fugsi"
    print(var2)

contoh5()
print(var2)