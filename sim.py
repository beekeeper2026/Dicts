import pgzrun, itertools, time, random

WIDTH=400
HEIGHT=400

positions=[(365, 35), (365, 365), (35, 365), (35, 35)]
block_positions=itertools.cycle(positions)

block=Actor("cube")
ship=Actor("flying_ship")
ship.pos=(200, 200)
block.pos=(35, 35)

def draw():
    screen.fill("Black")
    block.draw()
    ship.draw()

def move_block():
    animate(block, "bounce_end", duration=1, pos=next(block_positions))
move_block()
clock.schedule_interval(move_block, 1)


def ship_move():
    x=random.randint(400, 400)
    y=random.randint(400, 400)
    ship.target=x, y
    targetangle=ship.angle_to(ship.target)
    targetangle += 360*((ship.angle-targetangle +180) // 360)
    animate(ship, angle=targetangle, duration=1, on_finished=animate_ship)



def animate_ship():
    animate(ship, tween="accel_decel", pos=ship.target, duration=ship.distance_to(ship.target)/200, on_finished=ship_move)

ship_move()

pgzrun.go()