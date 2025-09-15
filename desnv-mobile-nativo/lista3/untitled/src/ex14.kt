fun main() {14
    print("Digite o preço 1: ")
    var menor = readln().toDouble()

    for (i in 2..6) {
        print("Digite o preço $i: ")
        val preco = readln().toDouble()
        if (preco < menor) {
            menor = preco
        }
    }

    println("O menor preço encontrado foi: R$ $menor")
}
