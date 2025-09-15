soma = 0
qtd_precos = 6

for i in range(1, qtd_precos + 1):
    preco = float(input(f"Digite o {i}º preço do produto: R$ "))
    soma += preco
    
media = soma / qtd_precos
print(f"\nO preço médio do produto nos últimos 30 dias é: R$ {media:.2f}")