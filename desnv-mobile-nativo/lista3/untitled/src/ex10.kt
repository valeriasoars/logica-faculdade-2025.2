fun main() {
    10
    var soma = 0.0
    val totalPrecos = 6

    for (i in 1..totalPrecos) {
        print("Digite o preço ${i}: R$ ")
        soma += readln().toDouble()
    }

    val media = soma / totalPrecos

    println("\nPreço médio do produto nos últimos 30 dias: R$ %.2f".format(media))
}
