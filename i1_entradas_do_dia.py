
n = 0
qtd = 0
total = 0
maior = 0

n = int(input("Quantas entradas foram registradas hoje? "))
   
for i in range(1, n + 1):
    qtd = int(input(f"Quantidade da entrada {i}: "))

    total = total + qtd

    if qtd > maior:
        maior = qtd

print("Total recebido:", total, "unidades")
print("Maior entrada:", maior, "unidades")


if n > 0:
  print("Média por entrada:", total / n)

# A média não deu igual nas duas linguagens, pois o Portugol
# realiza divisão inteira nesse caso, enquanto o Python usa
# divisão real com o operador /. O operador // no Python
# produz o mesmo resultado da divisão inteira do Portugol.