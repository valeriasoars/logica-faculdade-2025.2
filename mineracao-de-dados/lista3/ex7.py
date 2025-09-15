pontos = int(input("digite a quantidade de pontos do jogador: "))

somaPontos = 0

while pontos > 0:
    somaPontos = somaPontos + pontos
    pontos = int(input("digite a quantidade de pontos do jogador: "))
    

print(f"total de pontos: {somaPontos}")