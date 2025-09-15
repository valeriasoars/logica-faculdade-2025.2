# Vamos brincar com textos? Vocês já brincaram de ENIGMA? Você deve ler uma palavra chave com
# o máximo de 10 caracteres. Depois disso, você deve mudar cada letra por outra x vezes a frente
# da sua posição, por exemplo:
# ENTRADA: A M O R
# 0 1 2 3
# SAÍDA? A N Q U


palavra = input("Digite uma palavra-chave (máx 10 caracteres): ")[:10]

x = int(input("Digite o número de posições para deslocar cada letra: "))


alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

letras = list(palavra.upper())

codificada = []

for i, letra in enumerate(letras):
    if letra in alfabeto:
        indice = alfabeto.index(letra)
        novo_indice = (indice + x) % 26
        #novo_indice = (indice + i) % 26
        codificada.append(alfabeto[novo_indice])
    else:
        codificada.append(letra)    


print("Palavra codificada:", " ".join(codificada))
