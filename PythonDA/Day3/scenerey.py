from ursina import *

app = Ursina()

#sky
Sky()

#Ground
ground = Entity(
    model = 'plane',
    scale=50,
    texture='grass',
    texture_scale=(50,50),
    collider='box'
)

#Sun

sun = DirectionalLight()
sun.look_at(Vec3(1,-1,-1))


#Tree1
tree_trunk = Entity(
    model='cube',
    color=color.brown,
    scale=(0.5,3,0.5),
    position=(3,1.5,3)
)

tree_leaves = Entity(
    model = 'sphere',
    color=color.green,
    scale=2,
    position=(3,3.5,3)
)

tree_trunk2 = Entity(
    model='cube',
    color=color.brown,
    scale=(0.5,2,0.5),
    position=(-3,1.5,2)
)

tree_leaves2 = Entity(
    model='sphere',
    color=color.green,
    scale=2,
    position=(-3,3.5,2)
)

EditorCamera()

app.run()