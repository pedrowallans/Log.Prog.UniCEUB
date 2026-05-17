DiaA = int(input().split()[1])
HoraA, MinutoA, SegundoA = map(int, input().split(' : '))
DiaB = int(input().split()[1])
HoraB, MinutoB, SegundoB = map(int, input().split(' : '))

segundos = (SegundoB - SegundoA) % 60

segundoMAIOR = SegundoA > SegundoB 
minutos = (MinutoB - MinutoA - int(segundoMAIOR)) % 60 

MinutoMAIOR = MinutoA > MinutoB
Horas = (HoraB - HoraA - int (segundoMAIOR) or int (MinutoMAIOR)) % 24

HoraMAIOR = HoraA > HoraB
Dias = DiaB - DiaA - (int(segundoMAIOR) or int (MinutoMAIOR) or int(HoraMAIOR))

print(f'{Dias} dia(s)')
print(f'{Horas} hora(s)')
print(f'{minutos} minuto(s)')
print(f'{segundos} segundo(s)')