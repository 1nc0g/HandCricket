#toss
from select import select
import pygame
import random
import pygame
from one import one
from two import two
from three import three
from four import four
from five import five
from six import six
from reflection_of_one import rflxnone
from reflection_of_two import rflxntwo
from reflection_of_three import rflxnthree
from reflection_of_four import rflxnfour
from reflection_of_five import rflxnfive
from reflection_of_six import rflxnsix
from mergingbothmotions import combinedfistmotion

pygame.init()

screen = pygame.display.set_mode((1280,720))
'''select screen constants'''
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
blue = pygame.Color(114,211,254)
#clock
fps = 60
fpsClock = pygame.time.Clock()

#font
fontstyle='Calibri'
fOnt = pygame.font.SysFont(fontstyle,30)
#aa is antialias off or on
aa=True
toss=True

toss = True
br=True
tossselectscreen=False
tossing=False
batballchoice=False
#constants for tossing
rep_c=0
rep=2
rep_c_half=0
#tom is has the time of motion of the fist(in one direction)
tom=10
t=range(0,tom,1)
t=list(t)+list(range(tom,-1,-1))
pygame.math.enable_swizzling()
#half range
t_half=range(0,tom,1)
while toss:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            toss = False
            running = False
            toss = False
            break
        screen.fill(pygame.Color(0,0,0))
    #getting x and y coordinates of mouse
    mousex,mousey=pygame.mouse.get_pos()

    #displaying text on screen
    img = pygame.image.load('toss.png')
    screen.blit(img,(200,200))
    odd=pygame.image.load('odd blue.png')
    even=pygame.image.load('even blue.png')

    screen.blit(even,(680,360))
    screen.blit(odd,(200,360))
    pygame.display.update()
#for odd
    while mousex>=200 and mousex<=642 and mousey<=512 and mousey>=360:
        odd = pygame.image.load('odd red.png')
        screen.blit(odd,(200,360))
        mousex,mousey=pygame.mouse.get_pos()
        pygame.display.update()
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONDOWN:
                toss_even=False
                br=False
                tossselectscreen=True
                break
        if not br:
            break
    
#for even
    while mousex<=1122 and mousex>=680 and mousey>=358 and mousey<=506:
        even=pygame.image.load('even red.png')
        screen.blit(even,(680,360))
        pygame.display.update()
        mousex,mousey=pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONUP:
                br=False
                toss_even=True
                tossselectscreen=True
                break
        if not br:
            break

#tosstossselectscreen
    while tossselectscreen:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                tossselectscreen = False
                running = False
                toss = False
                break
        screen.fill(pygame.Color(0,0,0))
        #getting x and y coordinates of mouse
        mousex,mousey=pygame.mouse.get_pos()


        one(screen,blue,c_one[0],c_one[1],2,30)
        two(screen,blue,c_two[0],c_two[1],2,30)
        three(screen,blue,c_three[0],c_three[1],2,30)
        four(screen,blue,c_four[0],c_four[1],2,30)
        five(screen,blue,c_five[0],c_five[1],2,30)
        six(screen,blue,c_six[0],c_six[1],2,30)
        pygame.display.update()

    #for one
        while mousex>=117 and mousex<=276 and mousey<=300 and mousey>=137:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill((0,0,0))
            one(screen,blue,c_one[0],c_one[1]-10,2,30)
            two(screen,blue,c_two[0],c_two[1],2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1],2,30)
            five(screen,blue,c_five[0],c_five[1],2,30)
            six(screen,blue,c_six[0],c_six[1],2,30)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    tossselectscreen=False
                    tossing=True
                    player_choice=1
                    break
            if not tossselectscreen:
                break
    #for two   
        while mousex<=701 and mousex>=543 and mousey>=137 and mousey<=300:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill(pygame.Color(0,0,0))
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1]-10,2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1],2,30)
            five(screen,blue,c_five[0],c_five[1],2,30)
            six(screen,blue,c_six[0],c_six[1],2,30)  
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONUP:
                    tossselectscreen=False
                    tossing=True
                    player_choice=2
                    break
            if not tossselectscreen:
                break
    #for three
        while mousex<=1126 and mousex>=971 and mousey>=137 and mousey<=300:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill(pygame.Color(0,0,0))
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1],2,30)
            three(screen,blue,c_three[0],c_three[1]-10,2,30)
            four(screen,blue,c_four[0],c_four[1],2,30)
            five(screen,blue,c_five[0],c_five[1],2,30)
            six(screen,blue,c_six[0],c_six[1],2,30)  
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONUP:
                    tossselectscreen=False
                    tossing=True
                    player_choice=3
                    break
            if not tossselectscreen:
                break
    #for four
        while mousex<=276 and mousex>=117 and mousey>=426 and mousey<=540:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill(pygame.Color(0,0,0))
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1],2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1]-10,2,30)
            five(screen,blue,c_five[0],c_five[1],2,30)
            six(screen,blue,c_six[0],c_six[1],2,30)  
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONUP:
                    tossselectscreen=False
                    tossing=True
                    player_choice=4
                    break
            if not tossselectscreen:
                break
    #for five
        while mousex<=744 and mousex>=508 and mousey>=426 and mousey<=540:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill(pygame.Color(0,0,0))
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1],2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1],2,30)
            five(screen,blue,c_five[0],c_five[1]-10,2,30)
            six(screen,blue,c_six[0],c_six[1],2,30)  
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONUP:
                    tossselectscreen=False
                    tossing=True
                    player_choice=5
                    break
            if not tossselectscreen:
                break
    #for six
        while mousex<=1126 and mousex>=971 and mousey>=426 and mousey<=540:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill(pygame.Color(0,0,0))
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1],2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1],2,30)
            five(screen,blue,c_five[0],c_five[1],2,30)
            six(screen,blue,c_six[0],c_six[1]-10,2,30)  
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONUP:
                    tossselectscreen=False
                    player_choice=6
                    tossing=True
                    break
            if not tossselectscreen:
                break
        pygame.display.update()
    cpu_choice=random.randint(1,6)
#tossing
    while tossing:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                tossing = False
                toss=False

        while rep_c<rep:
            #200 is velo_y
            tossing=combinedfistmotion(screen,fps,fpsClock,250,t,50)
            if not tossing and tossing != None:
                toss=False
                break
            rep_c+=1

        #to avoid closing window

        if tossing == None:
            tossing = True


        '''half rep'''
        #1 half rep(starts from intial pos. and goes upto farthest displacement)
        while rep_c_half<1:
            tossing=combinedfistmotion(screen,fps,fpsClock,250,t_half,50)
            if not tossing and tossing != None:
                toss=False
                break
            rep_c_half+=1

        if tossing == None:
            tossing = True
        while tossing:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    tossing=False
                    toss=False
                    break
            screen.fill(pygame.Color(0,0,0))
            if player_choice==1:
                one(screen,blue,320,220+54.09090909090909,2,50)
            elif player_choice==2:
                two(screen,blue,320,220+54.09090909090909,2,50)
            elif player_choice==3:
                three(screen,blue,320,220+54.09090909090909,2,50)
            elif player_choice==4:
                four(screen,blue,320,220+54.09090909090909,2,50)
            elif player_choice==5:
                five(screen,blue,320,220+54.09090909090909,2,50)
            else:
                six(screen,blue,320,220+54.09090909090909,2,50)
            if cpu_choice == 1:
                rflxnone(screen,blue,320,220+54.09090909090909,2,50)
            elif cpu_choice == 2:
                rflxntwo(screen,blue,320,220+54.09090909090909,2,50)
            elif cpu_choice ==3:
                rflxnthree(screen,blue,320,220+54.09090909090909,2,50)
            elif cpu_choice==4:
                rflxnfour(screen,blue,320,220+54.09090909090909,2,50)
            elif cpu_choice==5:
                rflxnfive(screen,blue,320,220+54.09090909090909,2,50)
            elif cpu_choice==6:
                rflxnsix(screen,blue,320,220+54.09090909090909,2,50)
            if bool((cpu_choice+player_choice)%2==0)==toss_even:
                tossimg=pygame.image.load('win.png')
                tosswin=True
            else:
                tossimg=pygame.image.load('lose.png')
                tosswin=False
                bat=bool(random.randint(0,1))
            screen.blit(tossimg,(220,540))
            pygame.display.update()
            fpsClock.tick(fps)
            tonext=True
            while tonext:
                for event in pygame.event.get():
                    if event.type==pygame.MOUSEBUTTONDOWN:
                        tossing=False
                        batballchoice=True
                        tonext = False
                        break
                    if event.type==pygame.QUIT:
                        tossing=False
                        tonext=False
                        toss=False
                        break

    
#select bat or ball
    while batballchoice:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                batballchoice = False
                toss = False
                break
        if tosswin:
            screen.fill(pygame.Color(0,0,0))
            #getting x and y coordinates of mouse
            mousex,mousey=pygame.mouse.get_pos()

            #displaying text on screen
            choose= pygame.image.load('choose.png')
            screen.blit(choose,(200,190))
            bat=pygame.image.load('bat blue.png')
            ball=pygame.image.load('ball blue.png')
            screen.blit(ball,(680,360))
            screen.blit(bat,(200,360))
            while mousex>=200 and mousex<=642 and mousey<=512 and mousey>=360:
                bat = pygame.image.load('bat red.png')
                screen.blit(bat,(200,360))
                mousex,mousey=pygame.mouse.get_pos()
                pygame.display.update()
                for event in pygame.event.get():
                    if event.type==pygame.MOUSEBUTTONDOWN:
                        batballchoice=False
                        bat=True
                        toss=False
                        break
                if not batballchoice:
                    break
            
            while mousex<=1122 and mousex>=680 and mousey>=358 and mousey<=506:
                ball=pygame.image.load('ball red.png')
                screen.blit(ball,(680,360))
                pygame.display.update()
                mousex,mousey=pygame.mouse.get_pos()
                for event in pygame.event.get():
                    if event.type==pygame.MOUSEBUTTONUP:
                        batballchoice=False
                        bat=False
                        toss=False
                        break
                if not batballchoice:
                    break
            pygame.display.update()
        else:
            screen.fill(pygame.Color(0,0,0))

            if not bat:
                cpu_bat_img=pygame.image.load('opponent batting.png')
            else:
                cpu_bat_img=pygame.image.load('opponent ball.png')
            screen.blit(cpu_bat_img,(50,50))
            pygame.display.update()
pygame.quit()
quit()
    