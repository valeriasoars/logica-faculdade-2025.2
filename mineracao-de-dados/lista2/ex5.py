'''The Asa’s Club é um clube da cidade e você está trabalhando na portaria dela. 
As regras para comprar ingressos para o clube são claramente machistas, mas elas são aplicadas. 
As mulheres que chegarem até as 22h não pagam a entrada, mas depois desse horário, elas pagam metade do valor do ingresso.
 Os homens que chegarem até as 22h pagam 70% do ingresso, enquanto depois desse horário pagam o valor integral. 
 Você que não perdeu tempo, fez um programa para a portaria. Eu fico me perguntando porque tu se mete nessas coisas sem ganhar um centavo,
 mas tudo bem. 
'''


# melhorar

# ingresso = 100 
# horario = 22

# eMulher = False

# if eMulher and horario <= 22:
#     print('nao precisa pagar ingresso')
# elif eMulher and horario > 22:
#     desconto = ingresso - (ingresso * 0.5)
#     print(f'o valor é de {desconto}')
# elif not  eMulher and horario <=22:
#     desconto = ingresso * 0.70
#     print(f'o valor é de {desconto}')
# else:
    # print(f'o valor é {ingresso}')




# Ler informações do usuário
genero = input("Digite seu gênero (M/F): ").strip().upper()
hora = int(input("Digite a hora de chegada (0 a 23): "))
valor_ingresso = 300

# Calcular o valor do ingresso
if genero == "F":
    if hora <= 22:
        valor_ingresso  = 0
    else:
        valor_ingresso = valor_ingresso * 0.5
elif genero == "M":
    if hora <= 22:
        valor_ingresso  = valor_ingresso * 0.7
    else:
       valor_ingresso = valor_ingresso
else:
    print("Gênero inválido!")



print(f"O valor do ingresso ficou: R$ {valor_ingresso :.2f}")
