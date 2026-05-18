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
rezultats = aprekinat_derigumu(prece["derigums"], prece["atverts"])

# Izvade
print("Jaunais derīguma termiņš:", rezultats)