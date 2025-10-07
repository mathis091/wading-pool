import turtle

t = turtle.Turtle()

def draw_polygon(sides):
    angle = 360 / sides
    for i in range(sides):
        t.forward(100)
        t.right(angle)
    
    t.exitonclick()

draw_polygon(6)