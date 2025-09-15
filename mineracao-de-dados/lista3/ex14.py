qtd_precos = 6

# Lê o primeiro preço e assume como menor
menor_preco = float(input("Digite o 1º preço do produto: R$ "))

# Lê os próximos preços
for i in range(2, qtd_precos + 1):
    preco = float(input(f"Digite o {i}º preço do produto: R$ "))
    if preco < menor_preco:
        menor_preco = preco

print(f"\nO menor preço do produto durante o mês foi: R$ {menor_preco:.2f}")
