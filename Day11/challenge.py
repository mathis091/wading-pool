import turtle

toto = turtle.Screen()
toto.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.pensize(3)
t.color("yellow")

t.begin_fill()

# virage 1
t.left(90)
t.circle(50, 85)
t.circle(15, 110)
t.right(180)

# virage 2
t.circle(30, 150)
t.right(5)
t.forward(10)

# virage 3
t.right(90)
t.circle(-70, 140)
t.forward(40)
t.right(110)
 
# virage 4
t.circle(100, 30)
t.circle(30, 100)
t.left(50)
t.forward(50)
t.right(145)

# virage 5
t.forward(30)
t.left(55)
t.forward(10)

# mirroir

# virage 5
t.forward(10)
t.left(55)
t.forward(30)

# virage 4
t.right(145)
t.forward(50)
t.left(50)
t.circle(30, 100)
t.circle(100, 30)

# virage 3
t.right(110)
t.forward(40)
t.circle(-70, 140)
t.right(90)

# virage 2
t.forward(10)
t.right(5)
t.circle(30, 150)

# virage 1
t.right(180)
t.circle(15, 110)
t.circle(50, 85)

t.end_fill()

toto.exitonclick()