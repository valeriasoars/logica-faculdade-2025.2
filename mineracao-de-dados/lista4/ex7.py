# Colocar as coisas em ordem exige trabalho e dedicação, mas não só isso: existe técnica. Definir o
# que é maior, menor ou igual depende sempre de um critério. Neste desafio, você deve realizar a
# leitura de 10 valores numéricos. O seu objetivo é colocá-los em ordem crescente de valor. Por fim,
# você deve exibir a ordem original que os valores foram inseridos e depois eles ordenados.


lista_valores = []

for i in range(5):
    valor = int(input("digite um valor: "))
    lista_valores.append(valor)


print(f"ordem original {lista_valores}")

lista_valores.sort()
print(f"ordenados {lista_valores}")

