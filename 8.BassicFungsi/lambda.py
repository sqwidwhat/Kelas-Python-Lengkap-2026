#lambda expression
def kaliDua(var):
    varBaru = []
    for item in var:
        varBaru.append(item*2)
    return varBaru

num = [1,2,3,4]
print(kaliDua(num))

#function map
kaliduaLambda = lambda x : x*2
map(kaliduaLambda, num)
print(map(kaliduaLambda, num))

for item in map(kaliduaLambda, num):
    print(item)

print(list(map(kaliduaLambda, num)))
print(list(map(lambda x : x*3, num)))#satu baris jadi lebih praktis
print(tuple(map(lambda x : x*3, num)))

#filter()
print(list(filter(lambda x : x%2==0, num)))
print(list(filter(lambda x : x%2==1, num)))

#sorted()
var = [
    ("Alex" , 23),
    ("Arex" , 12),
    ("Agex" , 25)
]

print(sorted(var, key = lambda x: x[0]))
print(sorted(var, key = lambda x: x[1]))