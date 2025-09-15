fun main() {
    15
    println("Digite a temperatura do 1º dia: ")
    var temp = readln().toDouble()

    var minima = temp
    var maxima = temp

    for (i in 2..7) {
        print("Digite a temperatura do $i dia: ")
        temp = readln().toDouble()

        if (temp < minima) {
            minima = temp
        }
        if (temp > maxima) {
            maxima = temp
        }
    }

    println("A menor temperatura da semana foi: $minima °C")
    println("A maior temperatura da semana foi: $maxima °C")
}
