from ursina import *
import math

app = Ursina()

# Earth
earth = Entity(model='sphere',
               color=color.blue,
               scale=2)

# Moon
moon = Entity(model='sphere',
              color=color.white,
              scale=0.5,
              position=(4,0,0))

angle = 0

def update():
    global angle
    angle += time.dt
    moon.x = 4 * math.cos(angle)
    moon.z = 4 * math.sin(angle)

app.run()