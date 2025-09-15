'''Parabéns! Esse é o seu primeiro dia no estágio na rede de hotéis: DOM. O seu supervisor de estágio passou uma demanda que eles estão tendo em produção.
 As datas não estão sendo validadas corretamente pela função da API, então, ele resolveu pedir a você que desenvolvesse um programa que validasse a data. Você deve ler o dia,
   o mês e o ano e ao fim imprimir se a data é válida ou não. 
Não esqueça de verificar se o ano é bissexto ou não (se for bissexto, o mês de fevereiro terá 29 dias). '''

from datetime import  datetime, timedelta


# # data
# hoje = datetime.now()
# print(hoje)
# print(hoje.date())
# print(hoje.day)
# print(hoje.month)
# print(hoje.year)

# print(hoje.hour)
# print(hoje.minute)
# print(hoje.second)

# # variacoes de data
# amanha = hoje + timedelta(days=1) # soma mais um dia
# print(amanha)

# semana = hoje + timedelta(weeks=1)
# print(semana)


# data_contrato = datetime(year=2024, month=5, day=10)
# atraso = hoje - data_contrato
# print(atraso.days)
# print(data_contrato)


# # extrair datas em outros formatos

# data_contrato = datetime.strptime("01/09/2024", "%d/%m/%Y")
# print(data_contrato)


# # formato brasileiro
# print(hoje.strftime("%d/%m/%Y"))
# print(hoje.strftime("%A"))

dia = int(input())
mes = int(input())
ano = int(input())

try: 
    data = datetime(ano, mes, dia)
    print(f"data valida : {data.strftime('%d/%m/%Y')}")

    if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0: 
        print(f"o ano {ano} é BISSEXTO")
    else:
        print(f"o ano {ano} não é BISSEXTO")
except ValueError:
    print("data invalida")
