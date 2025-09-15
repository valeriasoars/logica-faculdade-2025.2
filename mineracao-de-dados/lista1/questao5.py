valorReal = float(input('valor que voce deseja levar RS: '))

euro = valorReal / 6.33
dolarCanadense = valorReal / 3.95
dolarAmericano = valorReal / 5.43
pesoArgentino = valorReal / 0.0041

print(f'na europa  {euro:.2f}. \nno canada  {dolarCanadense:.2f}. \nnos eua  {dolarAmericano:.2f}. \nna argentina  {pesoArgentino:.2f}')