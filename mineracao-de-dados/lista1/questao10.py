import math

area = float(input("Digite a área a ser pintada (m²): "))

folga = area * 0.10

area = area + folga

litros = area / 6


latas18 = math.ceil(litros / 18)
preco18 = latas18 * 80

galoes36 = math.ceil(litros / 3.6)
preco36 = galoes36 * 25



# folga = area * 0.10

# area = area + folga

# litrosFolga = area / 6


latas_misto = int(litros // 18)
restante = litros - (latas_misto * 18)
galoes_misto = math.ceil(restante / 3.6)
preco_misto = (latas_misto * 80) + (galoes_misto * 25)

print(f"Apenas latas de 18L: {latas18} latas - R$ {preco18:.2f}")
print(f"Apenas galões de 3,6L: {galoes36} galões - R$ {preco36:.2f}")
print(f"Mistura: {latas_misto} latas e {galoes_misto} galões - R$ {preco_misto:.2f}")


