'''Você agora quer fazer um programa apenas para exercitar a sua lógica. Basicamente, você viu que o IBGE faz uma consulta de 5 preços para ver a média de preços. 
Você resolveu fazer o seguinte: ler os valores, calcular a média e verificar quais valores estão acima da média. '''



p1 = float(input(""))
p2 = float(input(""))
p3 = float(input(""))
p4 = float(input(""))
p5 = float(input(""))


media = ( p1 + p2 + p3 + p4 + p5) / 5

print('valores acima da media: ')
if p1 > media:
    print(p1)

if p2 > media:
    print(p2)

if p3 > media:
    print(p3)

if p4 > media:
    print(p4)

if p5 > media:
    print(p5)


print(f"media: ${media}")



# Consulta de preços - inspirado no IBGE

# precos = []  # lista para armazenar os valores

# # Lendo os 5 preços
# for i in range(5):
#     valor = float(input(f"Digite o preço {i+1}: R$ "))
#     precos.append(valor)

# # Calculando a média
# media = sum(precos) / len(precos)

# # Exibindo a média
# print(f"\nMédia dos preços: R$ {media:.2f}")

# # Verificando quais estão acima da média
# print("Preços acima da média:")
# for valor in precos:
#     if valor > media:
#         print(f"R$ {valor:.2f}")
