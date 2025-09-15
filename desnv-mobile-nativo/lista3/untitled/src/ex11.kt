fun main() {
    11
    var soma = 0.0
    val diasSemana = 7

    for (dia in 1..diasSemana) {
        print("Digite a temperatura máxima do ${dia}º dia: ")
        soma += readln().toDouble()
    }

    val media = soma / diasSemana

    println("\nTemperatura média da semana: %.2f °C".format(media))
}
