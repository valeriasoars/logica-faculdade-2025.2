fun main(){
    val altura = 14

    for (i in 1..altura){
        for (espaco in 1..(altura - i)) {
            print(" ")
        }
     
        for (estrela in 1..(2 * i - 1)) {
            print("*")
        }
        println()
    }

}