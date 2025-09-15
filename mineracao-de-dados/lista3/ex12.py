soma_pesos = 0
qtd_bagagens = 0
valor_quilo = 10.0

peso = float(input("Digite o peso da bagagem (0 para encerrar): "))

while peso != 0:
    soma_pesos += peso
    qtd_bagagens += 1
    peso = float(input("Digite o peso da bagagem (0 para encerrar): "))

    if qtd_bagagens > 0:
        media_peso = soma_pesos / qtd_bagagens
        preco_medio = media_peso * valor_quilo
        print(f"\nPeso médio das bagagens: {media_peso:.2f} kg")
        print(f"Preço médio da bagagem: R$ {preco_medio:.2f}")
    else:
        print("\nNenhuma bagagem informada.")