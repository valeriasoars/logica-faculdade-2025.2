fun main() {
    6
    var total = 0.0

    print("Digite o preço do produto (0 para finalizar): ")
    var preco = readln().toDouble()

    while (preco != 0.0) {
        total += preco
        print("Digite o preço do próximo produto (0 para finalizar): ")
        preco = readln().toDouble()
    }

    println("\nTotal da compra: R$ %.2f".format(total))
}