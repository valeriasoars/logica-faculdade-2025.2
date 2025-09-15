preco = float(input("digite o preco do produto: "))

soma = preco

while preco != 0:
    preco = float(input(f"digite o preco do produto: "))
    soma = soma + preco

print(f" valor total: {soma}")