'''Você sabia que um ano tem 365 dias, 5 horas, 48 minutos e 48 segundos, aproximadamente? O calendário que temos hoje passou por várias 
transformações ao longo da história, saindo de calendários lunares para solares, tentando manter sempre a precisão quanto ao equinócio de primavera (quando começa a primavera). 
Se não considerássemos esse tempo excedente no ano, considerando apenas os 365 dias, em 372 anos, nós estaríamos adiantados 3 mês em relação ao sol, ou seja, estaríamos em junho, 
mas o sol estaria ainda em março. Por isso, de 4 em 4 anos, o mês de fevereiro tem 29 dias e o ano é chamado de bissexto. Então, a regra para um ano ser bissexto é:

ele precisa ser divisível por 4 
e se divisível por 100 precisa ser divisível por 400 ao mesmo tempo. 
Exemplos:
	1600, 2000, 2020, 2024 (anos bissextos), 
1900, 1800, 1700 (não são bissextos, apesar de serem divisíveis por 4, eles também se dividem por 100, mas não por 400).

Faça um programa que diga se um ano é bissexto ou não. 
'''

ano = int(input("Que ano voce quer analisar? "))

# se o ano for divisivel por 4 = true
# se o ano nao for divisiel por 100 = true
# se o ano for divisivel por 100 = false

# true com true = true o ano é bissexto
# true e false = false + se o ano for divisel por 400 = true ai o ano é bissexto
# mas se for true e false = false + false = ano nao bissexto
if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0: 
    print(f"o ano {ano} é BISSEXTO")
else:
    print(f"o ano {ano} não é BISSEXTO")