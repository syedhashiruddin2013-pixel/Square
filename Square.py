import turtle
turtle.Screen().bgcolor("brown")
turtle.Screen().setup(600,600)

polygon=turtle.Turtle()
side=4
angle=360/side
for i in range(side):
    polygon.forward(100)
    polygon.right(angle)
turtle.done()