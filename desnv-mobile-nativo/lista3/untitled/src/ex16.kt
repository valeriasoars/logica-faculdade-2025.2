fun main() {
    16

    val horaInicio = 8
    val horaFim = 17
    val intervaloMinutos = 30

    val totalHoras = horaFim - horaInicio
    val valoresPorHora = 60 / intervaloMinutos

    val totalValores = totalHoras * valoresPorHora

    // Das 08h às 17h, são 9 horas de coleta.
    //De 30 em 30 minutos → 2 valores por hora → 18 valores no total

    var maximo = 0.0

    for (i in 1..totalValores) {
        print("Digite a cotação $i: ")
        val valor = readln().toDouble()
        if (i == 1 || valor > maximo) {
            maximo = valor
        }
    }

    println("A maior cotação do dia foi: $maximo")
}
