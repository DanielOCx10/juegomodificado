from random import choice
from ursina import *


app = Ursina()

# mejora 1: Fondo
fondo = Entity(
    model='quad',
    texture='imagendefondo.jpg',
    scale=(16,9),
    z=5
)

# mejora 2: Musica
musica = Audio('musica.mp3', loop=True, autoplay=True, volume=0.8)

table = Entity(model='cube', color=color.black, scale=(2,1,3), rotation=(90,0,0))
ball = Entity(model='sphere', color=color.cyan, z=-1, scale=0.1, collider='box')

player1 = Entity(model='cube', color=color.cyan, scale=(0.6,0.1,1), position=(0,-1.4,-1), collider='box')
player2 = duplicate(player1, y=1.4, color=color.red)  #mejora = 3: Cambiar el color del segundo jugador a rojo(es el de arriba)

speed_x = 0.5
speed_y = 0.5
#se mejora 4: Agregar un marcador para mostrar el puntaje de cada jugador
score1 = 0
score2 = 0
score_text = Text(text="0 - 0", position=(-0.1,0.45), scale=2, color=color.white)

def reset_ball():
    global speed_x, speed_y
    ball.position = (0,0,-1)
    speed_x = choice([-0.5, 0.5])
    speed_y = choice([-0.5, 0.5])

def update():
    global speed_x, speed_y, score1, score2  


    player1.x += (held_keys['d'] - held_keys['a']) * time.dt * 2
    player2.x += (held_keys['right arrow'] - held_keys['left arrow']) * time.dt * 2
    
    player1.x = clamp(player1.x, -0.7, 0.7)
    player2.x = clamp(player2.x, -0.7, 0.7)


    ball.x += speed_x * time.dt
    ball.y += speed_y * time.dt


    if abs(ball.x) > 0.9:
        speed_x *= -1
        ball.x = 0.9 if ball.x > 0 else -0.9

    #aqui se agrega un punto al marcador
    if ball.y > 1.5:
        score1 += 1
        score_text.text = f"{score1} - {score2}"
        reset_ball()

        
    if ball.y < -1.5:
        score2 += 1
        score_text.text = f"{score1} - {score2}"
        reset_ball()


    hit_info = ball.intersects()
    if hit_info.hit:
      
        if hit_info.entity == player2 and speed_y > 0:
            speed_y = -speed_y
            speed_x *= 1.05 
            speed_y *= 1.05
        elif hit_info.entity == player1 and speed_y < 0:
            speed_y = -speed_y
            speed_x *= 1.05
            speed_y *= 1.05

camera.orthographic = True
camera.fov = 4

app.run()