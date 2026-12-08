#Del A – Gissa talet

import random

slumptal = random.randint(1, 200) #funktion som slumpar ett tal mellan 1 och 200
gissning = 0
antal_gissning = 0
max_försök = 10

print('Jag har valt ett tal mellan 1 och 200. Du har 10 försök.')

while gissning != slumptal: #loopar användarens gissning
    try:
        gissning = int(input('Gissa ett tal: '))
        antal_gissning += 1 #lagrar användarens antal försök

        if gissning < slumptal: #gissnigen är för låg
            print(f'Försök: {antal_gissning}')
            print('För lågt!')
	
        elif gissning > slumptal: #gissningen är för hög
            print(f'Försök: {antal_gissning}')
            print('För högt!')
        
        else:
            print(f'Grattis, du gissade rätt på {antal_gissning} försök!')
            break
    
        if antal_gissning >= max_försök: #stoppar användarens försök efter 10 gissningar
            print(f'Alla försök är slut, rätt tal var {slumptal}')
            break
    
    except:
        gissning == ValueError #felhanterar användarens inmatning (sträng och decimaltal)
        print('Det blev fel, ange ett tal: ')

