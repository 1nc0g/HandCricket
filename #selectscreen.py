#selectscreen
import pygame
from one import one
from two import two
from three import three
from four import four
from five import five
from six import six

pygame.init()
pygame.font.init()
screen=pygame.display.set_mode((1280,720))

#font
fontstyle='Calibri'
fOnt=pygame.font.SysFont(fontstyle,30)
aa=True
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

selectscreen=True
while selectscreen:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            selectscreen = False
            running = False
            toss = False
            break
    screen.fill(pygame.Color(0,0,0))
    #getting x and y coordinates of mouse
    mousex,mousey=pygame.mouse.get_pos()


    one(screen,color,c_one[0],c_one[1],2,30)
    two(screen,color,c_two[0],c_two[1],2,30)
    three(screen,color,c_three[0],c_three[1],2,30)
    four(screen,color,c_four[0],c_four[1],2,30)
    five(screen,color,c_five[0],c_five[1],2,30)
    six(screen,color,c_six[0],c_six[1],2,30)
    screen.blit(fOnt.render(str(mousex)+','+str(mousey),aa,pygame.Color(255,255,255)),(0,0))
    pygame.display.update()

#for one
    while mousex>=117 and mousex<=276 and mousey<=300 and mousey>=137:
        mousex,mousey=pygame.mouse.get_pos()
        screen.fill((0,0,0))
        one(screen,color,c_one[0],c_one[1]-10,2,30)
        two(screen,color,c_two[0],c_two[1],2,30)
        three(screen,color,c_three[0],c_three[1],2,30)
        four(screen,color,c_four[0],c_four[1],2,30)
        five(screen,color,c_five[0],c_five[1],2,30)
        six(screen,color,c_six[0],c_six[1],2,30)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONDOWN:
                selectscreen=False
                player_choice=1
                break
        if not selectscreen:
            break
#for two   
    while mousex<=701 and mousex>=543 and mousey>=137 and mousey<=300:
        mousex,mousey=pygame.mouse.get_pos()
        screen.fill(pygame.Color(0,0,0))
        one(screen,color,c_one[0],c_one[1],2,30)
        two(screen,color,c_two[0],c_two[1]-10,2,30)
        three(screen,color,c_three[0],c_three[1],2,30)
        four(screen,color,c_four[0],c_four[1],2,30)
        five(screen,color,c_five[0],c_five[1],2,30)
        six(screen,color,c_six[0],c_six[1],2,30)  
        pygame.display.update()     
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONUP:
                selectscreen=False
                player_choice=2
                break
        if not selectscreen:
            break
#for three
    while mousex<=1126 and mousex>=971 and mousey>=137 and mousey<=300:
        mousex,mousey=pygame.mouse.get_pos()
        screen.fill(pygame.Color(0,0,0))
        one(screen,color,c_one[0],c_one[1],2,30)
        two(screen,color,c_two[0],c_two[1],2,30)
        three(screen,color,c_three[0],c_three[1]-10,2,30)
        four(screen,color,c_four[0],c_four[1],2,30)
        five(screen,color,c_five[0],c_five[1],2,30)
        six(screen,color,c_six[0],c_six[1],2,30)  
        pygame.display.update()     
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONUP:
                selectscreen=False
                player_choice=3
                break
        if not selectscreen:
            break
#for four
    while mousex<=276 and mousex>=117 and mousey>=426 and mousey<=540:
        mousex,mousey=pygame.mouse.get_pos()
        screen.fill(pygame.Color(0,0,0))
        one(screen,color,c_one[0],c_one[1],2,30)
        two(screen,color,c_two[0],c_two[1],2,30)
        three(screen,color,c_three[0],c_three[1],2,30)
        four(screen,color,c_four[0],c_four[1]-10,2,30)
        five(screen,color,c_five[0],c_five[1],2,30)
        six(screen,color,c_six[0],c_six[1],2,30)  
        pygame.display.update()     
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONUP:
                selectscreen=False
                player_choice=4
                break
        if not selectscreen:
            break
#for five
    while mousex<=744 and mousex>=508 and mousey>=426 and mousey<=540:
        mousex,mousey=pygame.mouse.get_pos()
        screen.fill(pygame.Color(0,0,0))
        one(screen,color,c_one[0],c_one[1],2,30)
        two(screen,color,c_two[0],c_two[1],2,30)
        three(screen,color,c_three[0],c_three[1],2,30)
        four(screen,color,c_four[0],c_four[1],2,30)
        five(screen,color,c_five[0],c_five[1]-10,2,30)
        six(screen,color,c_six[0],c_six[1],2,30)  
        pygame.display.update()     
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONUP:
                selectscreen=False
                player_choice=5
                break
        if not selectscreen:
            break
#for six
    while mousex<=1126 and mousex>=971 and mousey>=426 and mousey<=540:
        mousex,mousey=pygame.mouse.get_pos()
        screen.fill(pygame.Color(0,0,0))
        one(screen,color,c_one[0],c_one[1],2,30)
        two(screen,color,c_two[0],c_two[1],2,30)
        three(screen,color,c_three[0],c_three[1],2,30)
        four(screen,color,c_four[0],c_four[1],2,30)
        five(screen,color,c_five[0],c_five[1],2,30)
        six(screen,color,c_six[0],c_six[1]-10,2,30)  
        pygame.display.update()     
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONUP:
                selectscreen=False
                player_choice=6
                break
        if not selectscreen:
            break

pygame.quit()
quit()