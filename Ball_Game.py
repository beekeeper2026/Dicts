import pgzrun


WIDTH=600
HEIGHT=600

ball_x=50
ball_y=100
GRAVITY=2000.00
ball_vx=200
ball_vy=0

def draw():
    screen.fill("White")
    pos=(ball_x, ball_y)
    screen.draw.filled_circle(pos, 40, "Black")



def update(dt):
    global ball_x, ball_vx, ball_vy, ball_y
    uy=ball_vy
    ball_vy += GRAVITY * dt
    ball_y += (uy + ball_vy) * 0.5 * dt
    if ball_y > 600:
        ball_y=600-40
        ball_vy = - ball_vy * 0.9
    ball_x += ball_vx * dt
    if ball_x > 600:
        ball_vx = -ball_vx
    if ball_x < 0:
        ball_vx = -ball_vx


def on_key_down(key):
    global ball_vy
    if key==keys.SPACE:
        ball_vy = -300




pgzrun.go()