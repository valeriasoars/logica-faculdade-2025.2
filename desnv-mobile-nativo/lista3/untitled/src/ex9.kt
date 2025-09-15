fun main() {
    9

    val totalAlunos = 25
    val totalNotas = 4

    for (aluno in 1..totalAlunos) {
        var soma = 0.0
        println("\nAluno $aluno: ")
        for (nota in 1..totalNotas) {
            print("Digite a nota do ${nota}º bimestre: ")
            soma += readln().toDouble()
        }

        val media = soma / totalNotas
        println("Média final do aluno $aluno: %.2f".format(media))
    }

}