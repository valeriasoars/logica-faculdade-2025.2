fun main(){
    var areaTotal = 0.0

    print("digite a área do cômodo (0 para finalizar): ")
    var area = readln().toDouble()

    while (area != 0.0) {
        areaTotal += area
        print("Digite a área do próximo cômodo (0 para finalizar): ")
        area = readln().toDouble()
    }

    println("\nÁrea total da casa/apartamento: $areaTotal")
}