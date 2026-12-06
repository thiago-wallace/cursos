from decimal import Decimal

x = '10'
y = '1000'
z = '3'

conta_a = Decimal(x) ** Decimal(y)
conta_b = Decimal(x) / Decimal(3)

print(conta_a % 1)
print(conta_b % 1)
