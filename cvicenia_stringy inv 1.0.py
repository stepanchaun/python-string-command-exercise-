# ============================================================================
# CVIČENIA NA PRECVIČENIE STRINGOV V PYTHONE
# ============================================================================

# ============================================================================
# PRÍKLAD 1: Základné operácie so stringmi
# ============================================================================
"""
Vytvorte string s vašim menom a priezviskom.
Vypíšte ho veľkými písmenami, malými písmenami a s prvým veľkým písmenom.
"""

# Vaše riešenie:
"""
meno=input("zadajte vase meno")
print(meno.upper())
print(meno.lower())
print(meno.title())
"""



# ============================================================================
# PRÍKLAD 2: Zisťovanie dĺžky a počítanie znakov
# ============================================================================
"""
Máte vetu: "Python je skvelý programovací jazyk"
Zistite dĺžku vety a koľkokrát sa v nej vyskytuje písmeno 'a'.
Výsledky vypíšte vo formáte: "Dĺžka: X, Počet 'a': Y"
"""

# Vaše riešenie:
"""
veta = "Python je skvelý programovací jazyk"
dlzka = len(veta)
pocet_a = veta.count('a')
print("dlzka:", dlzka , "pocet a:", pocet_a)
"""




# ============================================================================
# PRÍKLAD 3: Hľadanie a nahrádzanie
# ============================================================================
"""
Máte string: "Učím sa Java. Java je záživná."
Nahraďte všetky výskyty "Java" slovom "Python".
Vypíšte pôvodný aj nový text.
"""

# Vaše riešenie:
"""
text = "Učím sa Java. Java je záživná."
text2 = text.replace("Java", "Python")
print(text, text2)
"""



# ============================================================================
# PRÍKLAD 4: Rozdeľovanie stringov
# ============================================================================
"""
Máte email: "jan.novak@example.com"
Rozdeľte ho na používateľské meno a doménu pomocou split().
Vypíšte vo formáte: "Používateľ: XXX, Doména: YYY"
"""

# Vaše riešenie:
"""
email = "jan.novak@example.com"
x= email.split("@")
print("pouzivatel:", x[0], "domena:", x[1])
"""



# ============================================================================
# PRÍKLAD 5: Práca s medzerami
# ============================================================================
"""
Máte string: "   Python   "
Odstráňte medzery na začiatku, na konci a na oboch stranách.
Vypíšte všetky tri varianty (každú v apostrofoch aby boli vidieť medzery).
"""

# Vaše riešenie:
"""
text = "   Python   "
print("'", text.lstrip(), "'")
print("'", text.rstrip(), "'")
print("'", text.strip(), "'")
"""



# ============================================================================
# PRÍKLAD 6: Overovanie obsahu stringu
# ============================================================================
"""
Napíšte program, ktorý overí, či string obsahuje iba číslice.
Otestujte na týchto stringoch: "12345", "123abc", "3.14"
Pre každý vypíšte, či je číselný alebo nie.
"""

# Vaše riešenie:
"""
test1 = "12345"
test2 = "123abc"
test3 = "3.14"
print(test1.isdigit())
print(test2.isdigit())
print(test3.isdigit())
"""



# ============================================================================
# PRÍKLAD 7: Spájanie stringov
# ============================================================================
"""
Máte zoznam slov: ["Python", "je", "super"]
Spojte ich do jednej vety pomocou join() (oddelené medzerami).
Bonus: Spojte ich aj pomocou pomlčky "-".
"""

# Vaše riešenie:
"""
slova = ["Python", "je", "super"]
veta1 = " ".join(slova)
veta2 = "-".join(slova)
print(veta1,".", "bonus:", veta2)
"""



# ============================================================================
# PRÍKLAD 8: Hľadanie pozície podreťazca
# ============================================================================
"""
V stringu "Programovanie v Pythone je zábavné"
Nájdite pozíciu slova "Python" pomocou find() a index().
Vypíšte obe pozície.
Bonus: Skúste nájsť slovo "Java" pomocou find() - čo sa stane?
"""

# Vaše riešenie:
"""
text = "Programovanie v Pythone je zábavné"
pozicia_find = text.find("Python")
pozicia_index = text.index("Python")
print("Pozícia pomocou find():", pozicia_find)
print("Pozícia pomocou index():", pozicia_index)
java_find = text.find("Java")
print("pozicia Java: ", java_find) #zistit preco -1 , myslim ze lebo v pythone sa pocita od 0 a nie 1
"""


# ============================================================================
# PRÍKLAD 9: Kontrola začiatku a konca stringu
# ============================================================================
"""
Máte názov súboru: "dokument.pdf"
Skontrolujte, či sa končí príponou .pdf.
Skontrolujte, či sa začína slovom "dokument".
Vypíšte výsledky oboch kontrol.
"""

# Vaše riešenie:
"""
nazov = "dokument.pdf"
print(nazov.endswith(".pdf")) #teto funkcie vediet su dobre
print(nazov.startswith("dokument"))
"""


# ============================================================================
# PRÍKLAD 10: Formátovanie stringov
# ============================================================================
"""
Vytvorte vizitku s týmito údajmi:
Meno: "Anna Kováčová", Vek: 25, Mesto: "Bratislava"

Použijte f-stringy na vytvorenie pekne formátovaného výstupu.
Vizitka by mala vyzerať takto:

========================================
Meno: Anna Kováčová
Vek: 25 rokov
Mesto: Bratislava
========================================
"""

# Vaše riešenie:
"""
meno = "Anna Kováčová"
vek = 25
mesto = "Bratislava"
print("="*40)
print(f"Meno: {meno}") # ({})
print(f"Vek: {vek} rokov")
print(f"Mesto: {mesto}")
print("="*40)   
"""




# ============================================================================
# KONIEC CVIČENÍ
# ============================================================================
print("\n" + "="*50)
print("Všetky cvičenia dokončené!")
print("="*50)
