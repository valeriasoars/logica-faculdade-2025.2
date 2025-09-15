''''Um baralho contém 52 cartas de 4 tipos (naipes) diferentes: paus, espadas, copas e ouro. Em cada naipe, que consiste de 13 cartas, 3 dessas cartas contêm as figuras do rei,
 da dama e do valete, respectivamente. Faça um programa que leia um número de 1 a 13 e informe qual carta o número representa por extenso. 
Lembrando que temos algumas cartas especiais: 1 (Ás), 11 (Jalete), 12 (Rainha), 13 (Rei). '''


# Ler número da carta
numero = int(input("Digite um número de 1 a 13: "))

# Verificar se o número é válido
if numero < 1 or numero > 13:
    print("Número inválido! Deve ser entre 1 e 13.")
else:
    # Mapear números especiais para nomes
    if numero == 1:
        carta = "Ás"
    elif numero == 11:
        carta = "Valete"
    elif numero == 12:
        carta = "Rainha"
    elif numero == 13:
        carta = "Rei"
    else:
        carta = str(numero)  # para números de 2 a 10

    print(f"A carta é {carta}")