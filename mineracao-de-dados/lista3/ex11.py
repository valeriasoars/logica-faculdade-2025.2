soma = 0
dias = 7

print("Digite a temperatura máxima de cada dia da semana:")

for i in range(1, dias + 1):
    temp = float(input(f"Dia {i}: "))
    soma += temp
    
media = soma / dias
print(f"\nA temperatura média da semana foi: {media:.2f} ºC")