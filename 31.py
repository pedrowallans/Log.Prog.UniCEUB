Lados = input().split()

A, B, C = sorted(map(float, Lados), reverse=True)

if A >= (B + C):
    print('NAO FORMA TRIANGULO')
else:
    if (A * A) == ((B * B) + (C * C)):
        print('TRIANGULO RETANGULO')
    elif (A * A) > ((B * B) + (C * C)):
        print('TRIANGULO OBTUSANGULO')
    elif (A * A) < ((B * B) + (C * C)):
        print('TRIANGULO ACUTANGULO')

    Lados = [A, B, C]

    if Lados.count(A) == 2 or Lados.count(B) == 2:
        print('TRIANGULO ISOSCELES')
    if Lados.count(A) == 3:
        print('TRIANGULO EQUILATERO')