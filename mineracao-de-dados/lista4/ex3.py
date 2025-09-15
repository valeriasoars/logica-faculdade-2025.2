# O menor preço garantido é o que queremos. Nós procuramos em vários sites de compras o
# mesmo produto a fim de poupar o máximo possível. Você basicamente deve escrever um programa que leia 10 entradas de 
# preços de um mesmo produto e informe qual o menor preço encontrado entre eles e o seu índice. 

lista_precos = []

for i in range(3):
    preco_produto = float(input(f"digite o preco do produto {i + 1}: R$"))
    lista_precos.append(preco_produto)

menor = lista_precos[0]
indice_menor = 0

for i, preco in enumerate(lista_precos):
    if preco < menor:
        menor = preco
        indice_menor = i
    
print(f"O menor preço é R${menor:.2f}, encontrado no índice {indice_menor}")

