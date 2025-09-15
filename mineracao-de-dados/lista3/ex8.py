soma = 0
for i in range(1, 5):
    nota = float(input(f"digite a nota do {i} bimestre "))
    soma = soma + nota


media = soma / 4
print(media)