# Uma das maiores varejistas do mercado resolveu fazer uma promoção onde os clientes poderiam
# comprar apenas 5 produtos com descontos incríveis disponíveis. Você deve apenas ler o preço
# dos produtos na sequência e apresentar o total da compra do cliente.


lista_precos = []
soma = 0

for i in range(3):
    valor = float(input(f"digite o preco do {i+1} produto: R$"))
    lista_precos.append(valor)
    soma += valor

print(soma)


