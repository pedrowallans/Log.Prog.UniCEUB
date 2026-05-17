Dias = int(input())

Anos = Dias//365
Dias = Dias%365
Mes = Dias//30
Dias = Dias%30

print (f'{Anos} ano(s)')
print (f'{Mes} mes(es)')
print (f'{Dias} dia(s)')