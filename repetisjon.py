#import turtle fra turtle
import turtle

#Opperette turtle object
t = turtle.Turtle()
antall_linjer = int(input("Hvor mange linje vil du ha i spiralen? "))
lengde = 5
  
#Tegning spiralen
for i in range(antall_linjer):  #for-løkka
    t.forward(lengde)           #gå fram
    t.right(90)                 #snu 90 grader
    lengde +=5                  #øk lengden
    
turtle.done()
 
