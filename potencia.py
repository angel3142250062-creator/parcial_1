print("\033c")
def potencia(num,expo):
    potencia=num**expo
    return potencia

num=int(input("Numero: "))
expo=int(input("Exponente: "))

resul=potencia(num,expo)

print(f"La potencia es: {resul}")