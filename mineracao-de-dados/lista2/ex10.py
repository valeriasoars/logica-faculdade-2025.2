'''A minha sobrinha está aprendendo as letras do alfabeto. Ela ainda confunde o que é vogal e consoante.
 Você topou fazer comigo um programa que verifica se uma letra é vogal ou consoante. Então, é isso, né? Vamos lá? '''

letra = str(input()).upper()

vogais = ["a", "e", "i", "o", "u"]

if letra in vogais:
    print(f"a letra {letra} é vogal")
else: 
    print(f"a letra {letra} é consoante")