//TIP To <b>Run</b> code, press <shortcut actionId="Run"/> or
// click the <icon src="AllIcons.Actions.Execute"/> icon in the gutter.
fun main() {

// while -> executa uma instrução enquanto uma condição for verdadeira
// do while -> executa uma vez antes de entrar em loop

// when ->  parecido  com o if

// for -> percorre uma lista


    // entra em loop
   /* while (true){
        println("Hello")
    }*/

    /*var contador = 0
    while (contador < 5){
        println("Hello")
        contador++
    }*/

    /*var opcao = 0
    while (opcao != 2){
        print("(1) iniciar | (2) sair: ")
        opcao =  readln().toInt()

        if (opcao == 1){
            println("iniciando o jogo")
        }
    }
    println("finalizado")*/


   /* var opcao = 0
    while (true){
        print("(1) iniciar | (2) sair: ")
        opcao =  readln().toInt()

        if (opcao == 1){
            println("iniciando o jogo")
        }else{
            break
        }
    }*/


    while (false){
        print("nunca aparece")
    }

    do {
        println("vai ser executado uma vez")
    } while (false)


    val numero = -8
    when{
        numero > 0 -> {println("número é positivo")}
        numero < 0 -> {println("número é negativo")}
        else -> {print("zero")}
    }

    val mes = 2
    when(mes){
        1 -> print("janeiro")
        2 -> print("fevereiro")
        3 -> print("março")
        else -> print("erro")
    }

    println()
    val dia = 1
    val nomeDia = when(dia){
        1 -> "segunda"
        2 -> "terça"
        else -> "erro"
    }
    println(nomeDia)


    val nome = "madson"

    when(nome){
        "madson", "eduardo", "luis" -> print("nome valido")
        else -> println("nome invalido")
    }

    when(val sobrenome = "soares"){
        "sores", "azevedo", "moreira" -> print("valido")
        else -> println("ivalido")
    }


    val nomes = listOf("flavia", "gustavo", "ramon")
    for (nome in nomes){
        println(nome)
    }

    for (index in nomes.indices){
        println(index)
    }

    for (index in nomes.indices){
        println(nomes[index])
    }

    for ((index, nome) in nomes.withIndex()){
        println(nome)
        println(index)
    }

    nomes.forEach {
        println(it)
    }

    // 0..10 -> intervalo de inteiros entre 0 e 10

    for (index in 0..10){
        println(index)
    }

    for (index in 0..nomes.lastIndex){
        println(index)
    }



}