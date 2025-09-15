area = float(input("digite a area: "))

areaTotal = area

while area != 0:
    area = float(input("digite a area do comodo: "))
    areaTotal = areaTotal + area


print(f"area total = {areaTotal}")