''''Chega de trabalhar com datas! Agora vamos trabalhar com números aleatórios. Você está fazendo um sistema de rifas. Você deve ler o número máximo da rifa, 
por exemplo: 30, 50, 100, assim como o número da rifa apostado pelo usuário. Você deve fazer o sorteio e verificar se o número que o usuário escolheu foi o sorteado. 
Procure como gerar números aleatórios na internet. '''

import random

numero_max = int(input("Digite o número máximo da rifa: "))

numero_usuario = int(input("Digite o número que você apostou: "))


aleatorio = random.randint(1,numero_max)

print(f"Número sorteado: {aleatorio}")

if numero_usuario == aleatorio:
    print("o numero foi sorteado")
else:
    print("o numero nao foi sorteado")