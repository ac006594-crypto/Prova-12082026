

print("Algoritmo para solicitar 12 valores e deixar em ordem crscente ")
print()

valores = [0] * 12

for i in range(len(valores)):
    valores[i] = int(input(f"Digite o {i + 1}º valor: "))

#deixar os núemros em ordem crescente 
valores.sort()
print("Valores em ordem crescente")
for valor in valores:
    print(valor)
