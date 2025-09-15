//TIP To <b>Run</b> code, press <shortcut actionId="Run"/> or
// click the <icon src="AllIcons.Actions.Execute"/> icon in the gutter.
import java.time.LocalDate
import java.time.format.DateTimeFormatter



fun main() {

    print("Digite o dia: ")
    val dia = readln().toInt()

    print("Digite o mês: ")
    val mes = readln().toInt()

    print("Digite o ano: ")
    val ano = readLine()!!.toInt()

    try {
        val data = LocalDate.of(ano, mes, dia)
        val formatter = DateTimeFormatter.ofPattern("dd/MM/yyyy")
        println("Data válida: ${data.format(formatter)}")

        val bissexto = (ano % 4 == 0 && ano % 100 != 0) || (ano % 400 == 0)
        if (bissexto) {
            println("O ano $ano é BISSEXTO")
        } else {
            println("O ano $ano não é BISSEXTO")
        }
    } catch (e: Exception) {
        println("Data inválida")
    }


    println("Desconto aplicado: ${10 * 5 } ")
    print("Digite um numero: ")
    val num = readln().toInt()

    print("Digite o sucessor: ")
    val sucessor = readln().toInt()

    if (num + 1 == sucessor) {
        println("o numero $sucessor é sucessor de $num")
    }else{
        println("o numero $sucessor não é sucessor de $num")
    }



        print("Digite seu gênero (M/F): ")
        val genero = readLine()!!.trim().uppercase()

        print("Digite a hora de chegada (0 a 23): ")
        val hora = readLine()!!.toInt()

        var valorIngresso = 300.0

        when (genero) {
            "F" -> {
                valorIngresso = if (hora <= 22) {
                    0.0
                } else {
                    valorIngresso * 0.5
                }
            }
            "M" -> {
                valorIngresso = if (hora <= 22) {
                    valorIngresso * 0.7
                } else {
                    valorIngresso
                }
            }
            else -> {
                println("Gênero inválido!")
                return
            }
        }

        println("O valor do ingresso ficou: R$ $valorIngresso")

}