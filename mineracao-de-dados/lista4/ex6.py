# O Banco Central do Brasil (BACEN) é a instituição responsável pelo controle monetário do real
# brasileiro. Um dos fatores que o BACEN monitora é a variação do valor de moedas estrangeiras no
# mercado brasileiro. O preço do dólar é um deles. Nós vamos fazer um monitoramento simples do
# preço do dólar. Você deve criar um programa que leia 5 preços do dólar em casas de câmbio
# distintas. Após ler os valores, você deve calcular o valor médio da moeda no mercado.


valores_dolar = []
soma = 0

for i in range(5):
    valor = float(input(f"Digite o valor do dólar na casa de câmbio {i+1}: R$ "))
    valores_dolar.append(valor)
    soma += valor


media = soma / 5

# media = sum(valores_dolar) / len(valores_dolar)

print(media)
