'''
#Funkcija kasparbauda preces ar zemu krājumu
def zems_krajums(preces, slieksnis):
    rezultats = []

    for prece in preces:
        if prece["daudzums"] <= slieksnis:
           rezultats.append(prece["nosaukums"])

    return rezultats


# Datu piemērs
preces = [
    {"nosaukums": "Chanel Chance", "daudzums": 1},
    {"nosaukums": "Dior J'adore", "daudzums": 0},
    {"nosaukums": "Versace Bright Crystal", "daudzums": 5},
]

# Izvade
print(zems_krajums(preces, 3))
#Sagaidamais rezultāts: ["Chanel Chance", "Dior J'adore"]

# Funkcija, kas aprēķina preces derīguma termiņu pēc atvēršanas
from datetime import datetime, timedelta

def aprekinat_derigumu(deriguma_datums, atverts_dienas):
    derigums = datetime.strptime(deriguma_datums, "%d.%m.%Y")
    jaunais = derigums + timedelta(days=atverts_dienas)
    return jaunais.strftime("%d.%m.%Y")



# Datu piemērs
prece = {
  "nosaukums": "Chanel Chance",
  "derigums": "10.09.2026",
  "atverts": 30
}

# Funkcijas izsaukums
rezultats = aprekinat_derigumu(
    prece["derigums"],
    prece["atverts"]
)

# Izvade
print("Jaunais derīguma termiņš:", rezultats)


#Šī funkcija nepareizi strādā, jo tur neko nevaru piespiest. Ir tikai tie dati, kuri uzrakstīti jau funkcijā

'''

# Funkcija, kas pārbauda, vai precei ir zems krājums
def zems_krajums(nosaukums, daudzums, slieksnis):
    if daudzums <= slieksnis:
       return f"Precei '{nosaukums}' ir zems krājums!"
    else:
       return f"Precei '{nosaukums}' krājums ir pietiekams."

# Lietotājs ievada datus
nosaukums = input("Ievadi preces nosaukumu: ")
daudzums = int(input("Ievadi preces daudzumu: "))
slieksnis = int(input("Ievadi minimālo pieļaujamo daudzumu: "))

# Rezultāts
rezultats = zems_krajums(nosaukums, daudzums, slieksnis)
print(rezultats)

#termiņš

from datetime import datetime, timedelta

# Funkcija, kas aprēķina derīguma termiņu pēc atvēršanas
def aprekinat_derigumu(derigums, atverts):
    deriguma_datums = datetime.strptime(derigums, "%d.%m.%Y")
    jaunais = deriguma_datums + timedelta(days=atverts)
    return jaunais.strftime("%d.%m.%Y")

# Lietotājs ievada datus
nosaukums = input("Ievadi preces nosaukumu: ")
derigums = input("Ievadi derīguma termiņu (dd.mm.yyyy): ")
atverts = int(input("Ievadi dienu skaitu pēc atvēršanas: "))

# Aprēķins
rezultats = aprekinat_derigumu(derigums, atverts)

# Izvade
print("Prece:", nosaukums)
print("Jaunais derīguma termiņš:", rezultats)

#Saglabāšana datnē
datne = open("rezultats.txt", "w",encoding="utf-8")
datne.write("Preces nosaukums: " + nosaukums + "\n")
datne.write("Daudzums: " + str(daudzums) + "\n")
datne.write("Slieksnis: " + str(slieksnis) + "\n")
datne.write("Rezultāts: " + rezultats + "\n")
datne.close()