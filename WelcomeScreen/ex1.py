from audioop import avg


def convertirCelesius(f):
    return  (f-32)*(5/9)

def etat_temp(temp_c):
    if temp_c < 10:
        print("froid")
    elif temp_c >= 10 or temp_c < 25:
        print("moyenne")
    elif temp_c >= 25:
        print("chaud")
    else:
        print("temp")

def analyse_journee(*args):
    print(max(args))
    print(min(args))

# analyse_journee(5,6,7,8)


produits = [
    {
        "nom": "A",
        "prix": 120,
        "stock" : 5
    },{
        "nom": "B",
        "prix": 50,
        "stock" : 5
    },{
        "nom": "C",
        "prix": 50,
        "stock" : 5
    },{
        "nom": "D",
        "prix": 5,
        "stock" : 0

    }
]

def ex(products):
    return products["stock"] > 0


enStock = filter(ex, produits)

for x in enStock:
    print(x)

def TVA(x):
    return x["prix"] * 20 / 100

tv = map(TVA, produits)

for x in tv:
    print(x)


sortedPrix = sorted(produits,key=lambda x:x["prix"])

print(sortedPrix)

note = lambda x : x["prix"] / (x["stock"] + 1)

sortedNote = sorted(produits,key=lambda x:note(x))

print(sortedNote)

def fact(n):
    if n <= 1:
        return 1
    else:
        return n * fact(n - 1)

print(fact(5))

def calcule_puissance_recursive(n1,n2):
    if n2 == 0:
        return 1
    else:
        return calcule_puissance_recursive(n1,n2-1) * n1

print(calcule_puissance_recursive(9,2))

def palindrome(a):
    pass




