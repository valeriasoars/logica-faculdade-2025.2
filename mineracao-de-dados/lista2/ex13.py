''''Esse desafio vai exigir de você um pouco de curiosidade, eu já lhe aviso. Como eu sou generoso, vou lhe deixar uma dica aqui. 
 Bem, nesse desafio, você deve informar se a data do dia faz parte da primavera ou do outono. 
Um dia está na primavera se estiver entre 22/09 à 21/12 e o outono de datas entre 20/03 à 21/06. '''

from datetime import  datetime

data = datetime(year=2025, month=9, day=23)
# data = datetime.now()
ano = data.year

inicio_primavera = datetime(ano, 9, 22)
fim_primavera = datetime(ano, 12, 21)

inicio_outono = datetime(ano, 3, 20)
fim_outono = datetime(ano, 6, 21)

if inicio_primavera <= data <= fim_primavera:
    print("estamos na primavera")
elif inicio_outono <= data <= fim_outono:
    print("estamos nao outono")
else: 
    print("não é primavera nem outono")