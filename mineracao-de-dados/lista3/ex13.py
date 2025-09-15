max_jogadores = 6
maior_valor = 0
jogador_maior = 0

print("Digite o valor da jogada de cada jogador (1 a 6):")

for jogador in range(1, max_jogadores + 1):
        jogada = int(input(f"Jogador {jogador}: "))
        
        if jogada > maior_valor:
            maior_valor = jogada
            jogador_maior = jogador

print(f"\nO maior valor foi {maior_valor}, obtido pelo jogador {jogador_maior}.")