'''Na sua escola, você faz três avaliações no ano e a sua nota final é a média aritmética dessas três avaliações. 
Para você ser aprovado sua média deve ser maior ou igual a 7.0 pontos, caso contrário você estará reprovado. 
Faça um programa para ler suas notas e dizer se você está aprovado ou reprovado. '''


n1 = float(input('nota 1: '))
n2 = float(input('nota 2: '))
n3 = float(input('nota 3: '))

media = (n1 + n2 + n3) / 3

if media >= 7:
    print('aprovado')
else:
    print('reprovado')