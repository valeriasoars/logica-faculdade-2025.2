fun main() {
    12
    var somaPesos = 0.0
    var quantidade = 0

    print("Digite o peso da bagagem (0 para encerrar): ")
    var peso = readln().toDouble()

    while (peso != 0.0) {
        somaPesos += peso
        quantidade++
        print("Digite o peso da próxima bagagem (0 para encerrar): ")
        peso = readln().toDouble()
    }

    if (quantidade > 0) {
        val media = somaPesos / quantidade
        val preco = media * 10.0

        println("\nPeso médio das bagagens: %.2f kg".format(media))
        println("Preço médio da bagagem: R$ %.2f".format(preco))
    } else {
        println("\nNenhuma bagagem informada.")
    }
}
