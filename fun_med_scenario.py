#bygg funksjon med scenario
def beregn_areal(lengde, bredd):
    return lengde * bredd

def beregn_armering(areal, tettehet):
    return areal * tettehet

lengde = float(input("Lengde på betongplaten (m) : "))
bredd = float(input("Bredd på betongplaten (m) : "))
tetthet = float(input("Armeringstetther (m/m^2) :"))

areal = beregn_areal(lengde, bredd)
armering = beregn_armering(areal, tetthet)

print(f"Arealet av platen er {areal } m^2")
print(f"Du trenger {armering} meter armeringsjern.")


