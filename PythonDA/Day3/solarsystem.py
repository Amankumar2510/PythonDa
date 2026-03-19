from ursina import *
import math

app = Ursina()

# Sun
sun = Entity(model='sphere',
             color=color.yellow,
             scale=2)

# Planets
mercury = Entity(model='sphere', color=color.gray, scale=0.2)
venus   = Entity(model='sphere', color=color.orange, scale=0.3)
earth   = Entity(model='sphere', color=color.blue, scale=0.35)
mars    = Entity(model='sphere', color=color.red, scale=0.25)
jupiter = Entity(model='sphere', color=color.brown, scale=0.8)
saturn  = Entity(model='sphere', color=color.yellow, scale=0.7)
uranus  = Entity(model='sphere', color=color.cyan, scale=0.6)
neptune = Entity(model='sphere', color=color.azure, scale=0.6)

angle = 0

def update():
    global angle
    angle += time.dt

    mercury.x = 2 * math.cos(angle*4)
    mercury.z = 2 * math.sin(angle*4)

    venus.x = 3 * math.cos(angle*3)
    venus.z = 3 * math.sin(angle*3)

    earth.x = 4 * math.cos(angle*2)
    earth.z = 4 * math.sin(angle*2)

    mars.x = 5 * math.cos(angle*1.8)
    mars.z = 5 * math.sin(angle*1.8)

    jupiter.x = 7 * math.cos(angle)
    jupiter.z = 7 * math.sin(angle)

    saturn.x = 9 * math.cos(angle*0.8)
    saturn.z = 9 * math.sin(angle*0.8)

    uranus.x = 11 * math.cos(angle*0.6)
    uranus.z = 11 * math.sin(angle*0.6)

    neptune.x = 13 * math.cos(angle*0.5)
    neptune.z = 13 * math.sin(angle*0.5)

EditorCamera()

app.run()