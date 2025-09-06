# funksjon med returverdi
#e) og f)
import math

def arealen_til_sirkel(radien):
    areal = math.pi * (radien ** 2)
    return areal

#Kjøring oppgaven
print(arealen_til_sirkel(5))


#f)
radius = float(input("skrive radius til en sirkel : "))
resultat = math.pi * (radius ** 2)
print(resultat)

