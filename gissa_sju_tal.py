#Del B

import random

slump_lista = []
slump_lista = random.sample(range(1, 51), k=7) #listan har ett intervall och ska slumpmässigt välja 7 unika tal. random.randint kräver att jag gör fler loopar, därför använder jag random.sample istället
anv_tal = []    

print('Jag har valt 7 slumpmässiga nummer mellan 1-50, kan du gissa dem?')
print('Ange 7 tal mellan 1-50') #be användaren att mata in 7 tal inom intervallet


while len(anv_tal) < 7: #loop som körs när anv_tal innehåller 7 element
    
    try:
        tal = int(input(f'Tal {len(anv_tal) + 1}: ')) #användaren skriver in heltal för alla 7 tal

        if tal not in range(1, 51): #felhantering, tal som ej är inom intervallet
            print('Fel, du måste ange ett heltal mellan 1-50')
        
        elif tal in anv_tal: #felhantering upprepning av tal
            print('Fel, du har redan valt detta tal')

        else:
            anv_tal.append(tal) #lägger till användarens tal i listan
            
    
    except ValueError: #felhantering ogiltigt värde
        print('Fel, ange ett heltal mellan 1-50')


    
print('Dina tal har registrerats.')

anv_tal.sort() #sorterar listan i stigande ordning
slump_lista.sort() #sorterar listan i stigande ordning


print(f"Talen du har valt är: {', '.join(map(str, anv_tal))}") #f-sträng som radar upp allt i listan

print(f"Mina slumpmässiga tal var: {', '.join(map(str, slump_lista))}") #f-sträng som radar upp allt i listan 


#villkor om användaren har gissat rätt eller fel:
if anv_tal not in slump_lista: 
    print('Du gissade fel, bättre lycka nästa gång!')
else:
    print('Du gissade rätt!')


rätt_gissning = []

#räknar ut hur många tal som var rätt
for tal in anv_tal:
    if tal in slump_lista: 
        rätt_gissning.append(tal) #lägger till eventuell rätt gissat tal i listan

antal_rätt = len(rätt_gissning)
print(f'Antal rätt: {antal_rätt}')

if antal_rätt > 0:
    vilka_tal = '; '.join(map(str, rätt_gissning))
    print(f'Dessa tal gissade du rätt på: {vilka_tal}')
else:
    print('Inga rätt gissade tal denna gången')




#Del C – Testning

#Gällande för få tal, användaren har ingen möjlighet att ange för få tal. Efter varje inmatning frågar programmet efter nästa tal tills alla 7 tal är angivna. 

#Användaren kan ej mata in för många tal eftersom programmet avslutas och visar resultat när användaren har angivit sina 7 tal.

#När användaren skriver text istället för tal kraschar det inte, utan ett felmeddelande visas om att endast tal är rätt och ger användaren ett nytt försök.

#Om användaren anger ett tal utanför intervallet visas ett felmeddelande om att endast tal inom intervallet gäller och ger användaren ett nytt försök.


