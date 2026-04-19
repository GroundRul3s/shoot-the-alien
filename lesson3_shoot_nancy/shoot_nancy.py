import pgzrun
import random

WIDTH = 600
HEIGHT = 600

TITLE = "Pew pew the alien"

message = " "
alien = Actor("alien")

def draw():
    screen.clear()
    screen.fill("black")
    place_alien()
    alien.draw()
    screen.draw.text(message,center = (400,10),fontsize = 30)



def place_alien():
    alien.x = random.randint(50,WIDTH - 50)
    alien.y = random.randint(50,HEIGHT - 50)

def on_mouse_down(pos):
    global message 
    if alien.collidepoint(pos):
        message = "good shot"
        place_alien()
    else:
        message = "you missed"


pgzrun.go()