filo = input()
classe = input()
alimentacao = input()

if filo == 'vertebrado':
    if classe == 'ave':
        if alimentacao == 'carnivoro':
            print ('aguia')
        elif alimentacao == 'onivoro':
            print('pomba')
    elif classe == 'mamifero':
        if alimentacao == 'onivoro':
            print('homem')
        elif alimentacao == 'herbivaro':
            print('vaca')

elif filo == 'invertebrado':
    if classe == 'inseto':
        if alimentacao == 'hematofogo':
            print ('pulga')
        elif alimentacao == 'herbivoro':
            print('largata')
        elif classe == 'anelideo':
            if alimentacao == 'hematofago':
                print('sanguesuga')
            elif alimentacao == 'onivoro':
                print('minhoca')