qtdAlunos = 2
qtdNotas = 2

for i in range(1, qtdAlunos +1):
    print(f"Aluno {i}")
    soma = 0
    for j in range(1, qtdNotas + 1):
        nota = float(input(f"nota {j}: "))
        soma += nota
    media = soma / qtdNotas
    print(f"Média do aluno {i}: {media:.2f}")