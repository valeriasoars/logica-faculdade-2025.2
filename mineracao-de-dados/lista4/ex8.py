# Achar uma agulha em um palheiro não é uma tarefa fácil. Achar algo que se procura dentro de
# uma coleção de dados não é simples. Por isso, nós queremos que você procure o nome de uma
# pessoa dentro de uma lista de nomes. Você deve primeiro ler 10 nomes. Depois, você pode dar a
# oportunidade de uma pessoa procurar algum nome dentro dessa coleção. Se o nome existir, você
# deve dizer a posição do nome, se ele não existir, você deve retornar -1.



nomes = []

for i in range(3):
    nome = input(f"Digite o nome {i+1}: ")
    nomes.append(nome)


nome_procurado = input("\nDigite o nome que deseja procurar: ")


if nome_procurado in nomes:
    posicao = nomes.index(nome_procurado)
    print(f"O nome '{nome_procurado}' foi encontrado na posição {posicao}.")
else:
    print(-1)

