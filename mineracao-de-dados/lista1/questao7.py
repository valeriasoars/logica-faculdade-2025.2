totalConta = float(input('valor total da conta RS: '))
pessoas = int(input('quantidade de pessoas na mesa: '))
pessoas = pessoas - 1

valorPraCada = totalConta / pessoas

print('cada um vai pagar {:.2f} reais'.format(valorPraCada))