fun main() {
    13
    var vencedor = 0
    var maior = 0

    for (i in 1..6) {
        print("jogada do jogador $i: ")
        val jogada = readln().toInt()
        if (jogada > maior) {
            maior = jogada
            vencedor = i
        }
    }

    println("Maior valor: $maior (Jogador $vencedor)")
}
