import turtle
toto = turtle.Screen()
toto.bgcolor("black")
titi = turtle.Turtle()
titi.color("red")
for i in range(3):
    titi.right(90)
    titi.circle(442)
toto.exitonclick()

# Ca va ouvrir une page avec un fond
# noir le curseur sera rouge et ca va
# faire 3 fois en boucle: rotationer le
# curseur a droite et faire un arc de
# cercle de taille 42 et ensuite on peut quitter
# en cliquand tu l'ercran. je pense que ca
# va faire 3 cercle rouge sur fond noir