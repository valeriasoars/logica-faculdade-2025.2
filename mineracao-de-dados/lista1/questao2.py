peso = float(input('digite o peso: '))
altura = float(input('digite a altura: '))

imc = peso / (altura * altura)

print('o seu imc é de {:.2f}'.format(imc))