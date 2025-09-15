# O Banco Central do Brasil (BACEN) é a instituição responsável pelo controle monetário do real brasileiro. Um dos fatores que o BACEN 
# monitora é a variação do valor de moedas estrangeiras no mercado brasileiro. O preço do dólar é um deles. Nós vamos fazer um monitoramento simples do 
# preço do dólar. Você deve criar um programa que leia 5 preços do dólar em casas de câmbio distintas. Após ler os valores, por favor, imprima-os na ordem de leitura. 


precos_dolar = []

for i in range(5):
    preco = float(input(f"digite o preço do dólar na casa de câmbio {i + 1}: "))
    precos_dolar.append(preco)

print("preços na irdem de leitura: ")
for i, preco in enumerate(precos_dolar, start=1):
    print(f"casa de câmbio {i}: R$ {preco:.2f}")


for preco in precos_dolar:
    print(f"R$ {preco:.2f}")   