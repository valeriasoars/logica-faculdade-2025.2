fun main() {
    var somaPontos = 0

    print("Digite o ponto do jogador (-1 para finalizar): ")
    var ponto = readln().toInt()

    while (ponto > 0) {
        somaPontos += ponto
        print("Digite outro ponto (-1 para finalizar): ")
        ponto = readln().toInt()
    }

    println("\nTotal de pontos: $somaPontos")
}