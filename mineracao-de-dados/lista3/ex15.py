    dias = 7

    # Inicializa com o primeiro valor lido
    temp_max = float(input("Digite a temperatura máxima do dia 1: "))
    temp_min = float(input("Digite a temperatura mínima do dia 1: "))

    maior_maxima = temp_max
    menor_minima = temp_min

    # Lê os próximos 6 dias
    for i in range(2, dias + 1):
        temp_max = float(input(f"Digite a temperatura máxima do dia {i}: "))
        temp_min = float(input(f"Digite a temperatura mínima do dia {i}: "))

        if temp_max > maior_maxima:
            maior_maxima = temp_max
        if temp_min < menor_minima:
            menor_minima = temp_min

    print(f"\nA maior temperatura da semana foi: {maior_maxima:.2f} ºC")
    print(f"A menor temperatura da semana foi: {menor_minima:.2f} ºC")