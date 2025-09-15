'''Dessa vez, lhe iludiram e disseram que iam pagar para você fazer um programa, mas no fundo você sabe que não vai receber. 
Você foi contratado para criar um programa de promoção do dia do consumidor. Basicamente, você vai ler o total da compra de um consumidor e aplicar o desconto conforme abaixo:

	total compra	desconto
	< 50,00		5%
	< 100,00		10%
< 200,00		20%
< 500,00		25%
>= 500, 00		30%

Por fim, você deve imprimir o valor total da compra após o desconto.  
'''

# totalCompra = float(input())


# if totalCompra < 50:
#     totalCompra = totalCompra - (totalCompra * 0.05)
# elif totalCompra < 100:
#     totalCompra = totalCompra - (totalCompra * 0.10)
# elif totalCompra < 200:
#     totalCompra = totalCompra - (totalCompra * 0.20)
# elif totalCompra < 500:
#     totalCompra = totalCompra - (totalCompra * 0.25)
# else:
#     totalCompra = totalCompra - (totalCompra * 0.30)



# print(f"total da compra fica ${totalCompra:.2f}")





# Programa de Promoção do Dia do Consumidor

# Lê o valor total da compra
total = float(input("Digite o valor total da compra: R$ "))

# Aplica o desconto conforme a tabela
if total < 50:
    desconto = 0.05
elif total < 100:
    desconto = 0.10
elif total < 200:
    desconto = 0.20
elif total < 500:
    desconto = 0.25
else:  # total >= 500
    desconto = 0.30

# Calcula o valor com desconto
valor_final = total - (total * desconto)

# Mostra o resultado
print(f"Valor original: R$ {total:.2f}")
print(f"Desconto aplicado: {desconto * 100:.0f}%")
print(f"Valor final da compra: R$ {valor_final:.2f}")
