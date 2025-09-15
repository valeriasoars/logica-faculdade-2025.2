fun main() {
    8
    var soma = 0.0
    val totalNotas = 4

    for (i in 1..totalNotas) {
        print("Digite a nota do ${i}º bimestre: ")
        soma += readln().toDouble()
    }

    val media = soma / totalNotas

    println("\nMédia final: %.2f".format(media))
}
