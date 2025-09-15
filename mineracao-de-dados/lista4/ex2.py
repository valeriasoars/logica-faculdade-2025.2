# Você está aprendendo inglês e resolveu brincar com as suas letras de música favoritas. A brincadeira é muito simples: você deve ler as primeiras 10 linhas da música e
# depois colocar a letra da música em ordem inversa, 
# ou seja, a última linha da letra da música deve ser a primeira a ser exibida e vice-versa. 

linhas_musica = []

for i in range(3):
    letra = str(input(f"digite a linha {i} da musica: "))
    linhas_musica.append(letra)


print("letra da música em ordem inversa: ")
for letra in reversed(linhas_musica):
    print(f"{letra}")