import turtle

# Set up screen
screen = turtle.Screen()
screen.bgcolor("silver")

pen = turtle.Turtle()
pen.pensize(3)

# Draw face
pen.fillcolor("pink")
pen.begin_fill()
pen.circle(200)
pen.end_fill()

# Eyes
pen.penup()
pen.goto(-40, 120)
pen.pendown()
pen.fillcolor("black")
pen.begin_fill()
pen.circle(10)
pen.end_fill()

pen.penup()
pen.goto(40, 120)
pen.pendown()
pen.begin_fill()
pen.circle(10)
pen.end_fill()

# Smile
pen.penup()
pen.goto(-40, 85)
pen.setheading(-60)
pen.pendown()
pen.circle(50, 120)

turtle.done()