#select screen layout
import pygame
from one import one
from two import two
from three import three
from four import four
from five import five
from six import six

#screen
screen = pygame.display.set_mode((1280,720))

#margin
mgn=60

#cy_1 is y coordinate of center of one two and three
cy_1=180+3*mgn/4
#center of one
c_one=pygame.Vector2(1280/6,cy_1)
#center of two
c_two=pygame.Vector2(640,cy_1)
#center of three
c_three= pygame.Vector2(1280*(5/6),cy_1)

#cy_2 is y coordinate of center of four five and six
cy_2=440+5*(mgn/4)
#center of four
c_four=pygame.Vector2(1280/6,cy_2)
#center of five
c_five=pygame.Vector2(640,cy_2)
#center of six
c_six=pygame.Vector2(1280*(5/6),cy_2)

#colors
color = pygame.Color(114,211,254)

running = True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running = False
            break

    one(screen,color,c_one[0],c_one[1],2,30)
    two(screen,color,c_two[0],c_two[1],2,30)
    three(screen,color,c_three[0],c_three[1],2,30)
    four(screen,color,c_four[0],c_four[1],2,30)
    five(screen,color,c_five[0],c_five[1],2,30)
    six(screen,color,c_six[0],c_six[1],2,30)
    pygame.display.update()
pygame.quit()
