#oppgaven b) og c)

#def funksjon

#alternative 1
tall = int(input("enter the number : "))
def sjekk_verdi1():
        if(tall > 0):
            print("Verdien har økt med" , tall)
        elif(tall < 0):
            print("Verdien har sunket med" , abs(tall))
        else:
            print("0 Verdien")
    
sjekk_verdi1()

#alternative 2

def sjekk_verdi2(tall):
        if(tall > 0):
            print("Verdien har økt med" , tall)
        elif(tall < 0):
            print("Verdien har sunket med" , abs(tall))
        else:
           print("0 Verdien")
    
sjekk_verdi2(5)
sjekk_verdi2(-5)
sjekk_verdi2(0)