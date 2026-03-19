import turtle
import time

from numpy import size

screen = turtle.Screen()
screen.bgcolor("Black")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.color("red")

def draw_heart(size):
    pen.begin_fill()
    pen.left(140)
    pen.forward(size)

    pen.circle(-size/2,200)
    pen.left(120)
    
    pen.circle(-size/2,200)
    pen.forward(size)
    pen.end_fill()
    pen.setheading(0)
    

#text turtle

text = turtle.Turtle()
text.hideturtle()
text.color("white")
text.penup()
text.goto(0, -20)
text.write("SAKSHI", align="center",font=("Arial",24,"bold"))


#beating animation

while True:
    pen.clear()
    pen.penup()
    pen.goto(0,-50)
    pen.pendown()
    draw_heart(180)
    
    time.sleep(0.5)
    
    pen.clear()
    pen.penup()
    pen.goto(0,-40)
    pen.pendown()
    draw_heart(250)
    
    time.sleep(0.5)


