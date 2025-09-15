'''Em um jogo de tabuleiro, um jogador pode movimentar uma peça apenas se o número do seu dado for maior que o do seu adversário. 
Faça um programa que informe se o jogador pode ou não jogar aquela partida. 
Leia o número do dado do jogador e do seu adversário e informe quem deve jogar. No caso de empate, nenhum dos jogadores joga. '''


jogador1 = int(input())
jogador2 = int(input())


if jogador1 == jogador2:
    print("empate")
elif jogador1 > jogador2: 
    print("joogador 1 joga a partida")
else:
    print("joogador 2 joga a partida")