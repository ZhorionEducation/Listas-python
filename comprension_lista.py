lista = ["apple", "banana", "cherry", "mango"]

nueva_lista = []

for x in lista:
    if "a" in x:
        nueva_lista.append(x)
print(nueva_lista)


# con comprension

nueva_lista2 = [x for x in lista if "c" in x]
print(nueva_lista2)