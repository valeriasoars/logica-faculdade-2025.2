'''Você sabe que o “par ou ímpar” é o modo tradicional de escolher algo pela sorte. Normalmente, as duas pessoas usam apenas
 uma mão e escolhem o número de dedos que desejam. Você soma o total de dedos e verifica se o número é ímpar ou par. Um número é par
 se a sua divisão inteira por 2 resta zero, um número é ímpar no caso contrário.
 Então, faça isso. Leia o número de dedos da mão de cada jogador e diga se o resultado deu ímpar ou par. '''

pessoa1 = int(input('digite um numero: '))
pessoa2 = int(input('digite um numero: '))

soma = pessoa1 + pessoa2

if soma % 2 == 0:
    print(f'o numero {soma} é par')
else:
    print(f'o numero {soma} é impar')

