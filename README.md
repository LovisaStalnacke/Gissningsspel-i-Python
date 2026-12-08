# Gissningsspel i Python

Detta repository innehåller två enklare konsolbaserade gissningsspel skrivna i Python. Projekten fokuserar på loopar, villkorssatser, listor och felhantering vid användarinmatning.

## Innehåll

### 1. Gissa talet (`gissa_talet.py`)
Ett klassiskt gissningsspel där datorn slumpar fram ett heltal mellan 1 och 200.
* **Regler:** Spelaren har max 10 försök på sig att hitta rätt tal.
* **Funktioner:** Ger ledtrådar om gissningen är för hög eller för låg, samt hanterar ogiltig inmatning (t.ex. bokstäver) utan att programmet kraschar.

### 2. Gissa 7 tal / Lotto (`gissa_sju_tal.py`)
Ett lottoliknande spel där datorn väljer ut 7 unika slumpmässiga tal mellan 1 och 50.
* **Regler:** Spelaren matar in 7 egna unika tal inom samma intervall.
* **Funktioner:** 
  * Förhindrar dubbletter och tal utanför intervallet 1–50.
  * Sorterar både spelarens och datorns tal i stigande ordning.
  * Visar hur många och exakt vilka tal spelaren gissade rätt på.

## Så här kör du spelen

1. Se till att du har **Python 3** installerat på din dator.
2. Klona detta repository eller ladda ner filerna.
3. Öppna terminalen/kommandotolken i mappen och kör valfritt spel:

```bash
python gissa_talet.py
```
eller
```bash
python gissa_sju_tal.py
```

## Testning och felhantering
Programmen är testade för att hantera vanliga inmatningsfel:
* **Fel datatyp:** Om användaren skriver in text eller decimaltal istället för heltal visas ett felmeddelande och spelaren får försöka igen.
* **Utanför intervall / Dubbletter:** I del B kontrolleras att varje tal ligger mellan 1 och 50 samt att samma tal inte anges två gånger.
* **Antal inmatningar:** Spelaren tvingas ange exakt 7 giltiga tal innan resultatet räknas ut.
