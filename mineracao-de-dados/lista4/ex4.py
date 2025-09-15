# O mundo está ficando cada vez mais quente. O ano de 2024 foi classificado como o mais quente já registrado desde a revolução industrial. 
# Nós estamos monitorando quais os dias mais quentes da semana a partir dos registros meteorológicos disponíveis. Você deve ler as temperaturas 
# dos últimos 7 dias e informar qual dia da semana foi o mais quente.  

nomes_dias = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]

temperaturas = []

for i in range(3):
    temp = float(input(f"digite a temperadura de {nomes_dias[i]}: "))
    temperaturas.append(temp)
    

maior_temp = temperaturas[0]
dia_quente = 0

for i, valor in enumerate(temperaturas):
    if valor > maior_temp:
        maior_temp = valor
        dia_quente = i
    
print(f"maior temperatura: {maior_temp}. dia da semana: {nomes_dias[dia_quente]}")



