var = "selamat"
list_vaar = [i for i in var]
print(list_vaar)

var1 = [1, 2, 3, 4, 5]
list_var = [item*2  for item in var1]
print(list_var)

list_var2 = [i for i in range(1, 11)]
print(list_var2)

list_var3 = [i for i in range(2, 21, 2)]
print(list_var3)


list_var4 = [i for i in range(2, 21) if i%2==1]
print(list_var4)

var = "selamat"
list_vaar = [i for i in var if i == 'a']
print(list_vaar)

list_var4 = ["Ganjil" if i%2==1 else i for i in range(2, 21)]
print(list_var4)

var = [1,2,3]
var2 = [3,2,1]
var3 = [x * y for x in var for y in var2]
print(var3)