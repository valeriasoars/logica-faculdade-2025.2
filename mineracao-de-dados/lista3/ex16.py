total_valores = 18

# Lê todos os valores de cotação de uma vez, separados por espaço
valores = input(f"Digite os {total_valores} valores de cotação, separados por espaço: ").split()

# Converte para float
valores = [float(v) for v in valores]

# Encontra o valor máximo
valor_maximo = max(valores)

print(f"\nO valor máximo da cotação do dólar hoje foi: R$ {valor_maximo:.2f}")
