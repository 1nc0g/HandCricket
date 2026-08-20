import pygame
from reflection_of_five import rflxnfive
from five import five
from four import four
from one import one
from reflection_of_four import rflxnfour
from reflection_of_one import rflxnone
from reflection_of_six import rflxnsix
from reflection_of_three import rflxnthree
from reflection_of_two import rflxntwo
from rflxn import rflxn
from mergingbothmotions import combinedfistmotion
from fistmotion_function import fistmotion
from six import six
from three import three
from two import two
from pyco import pyco
import random
from resizeimg import resizeimg
#initiate program
pygame.init()
pygame.font.init()

#creating a window
screen = pygame.display.set_mode((1280,720))

#clock
fps = 60
fpsClock = pygame.time.Clock()

#initial constants
#tom is has the time of motion of the fist(in one direction)
tom=10
t=range(0,tom,1)
t=list(t)+list(range(tom,-1,-1))
pygame.math.enable_swizzling()
#half range
t_half=range(0,tom,1)


#number of repetitions of fist motion
rep = 2
rep_c= 0
rep_c_half=0
#score
score=0

#colors
blue = pygame.Color(114,211,254)

#refected fist motion
from reflected_fist_motion import reflectedfistmotion

'''font'''
fontstyle='Calibri'
fOnt = pygame.font.SysFont(fontstyle,30)
rules_fOnt = pygame.font.SysFont(fontstyle,30)
#aa is antialias off or on
aa=True

'''constants for select screen'''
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


#initial bool variables
startscreen = True
selectscreen=False
running = True
toss = False
br=True
tossselectscreen=False
tossing=False
batballchoice=False
firstinnings=True
end_screen=False
playing=False
rules_running=False
#running window
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
            break
    if not running:
        break
    #start screen
    while startscreen:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                startscreen = False
                running = False
                toss = False
                pygame.quit()
                quit()
                break
        screen.fill(pygame.Color(0,0,0))
        #getting x and y coordinates of mouse
        mousex,mousey=pygame.mouse.get_pos()

        #displaying text on screen
        img = pygame.image.load('Handcricket_text.png')
        screen.blit(img,(200,200))
        strt=pygame.image.load('start blue.png')
        rules=pygame.image.load('rules blue.png')

        screen.blit(rules,(680,360))
        screen.blit(strt,(200,360))
        while mousex>=200 and mousex<=642 and mousey<=512 and mousey>=360:
            strt = pygame.image.load('start red.png')
            screen.blit(strt,(200,360))
            mousex,mousey=pygame.mouse.get_pos()
            pygame.display.update()
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    startscreen=False
                    toss=True
                    break
            if not startscreen:
                break
        
        while mousex<=1122 and mousex>=680 and mousey>=358 and mousey<=506:
            rules=pygame.image.load('rules red.png')
            screen.blit(rules,(680,360))
            pygame.display.update()
            mousex,mousey=pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    startscreen=False
                    rules_running=True
                    break
            if not startscreen:
                break
        pygame.display.update()
    
    #rules
    while rules_running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                quit()
        screen.fill(pygame.Color(0,0,0))
        one(screen,blue,80,80,2,17)
        two(screen,blue,80,180,2,17)
        three(screen,blue,80,285,2,17)
        four(screen,blue,80,400,2,17)
        five(screen,blue,90,520,2,16)
        six(screen,blue,80,650,2,18)
        one_txt_img=pygame.image.load('1 run.png')
        two_txt_img=pygame.image.load('2 runs.png')
        three_txt_img=pygame.image.load('3 runs.png')
        four_txt_img=pygame.image.load('4 runs.png')
        five_txt_img=pygame.image.load('5 runs.png')
        six_txt_img=pygame.image.load('6 runs.png')
        rules_txt_img=pygame.image.load('rules red.png')
        toss_txt_img=pygame.image.load('toss.png')
        game_txt_img=pygame.image.load('game.png')
        #resizing images
        game_txt_img=resizeimg(game_txt_img,1/2)
        toss_txt_img=resizeimg(toss_txt_img,1/2)
        rules_txt_img=resizeimg(rules_txt_img,1/(3/2)**(1/2))
        one_txt_img=resizeimg(one_txt_img,1/(2)**(1/2))
        two_txt_img=resizeimg(two_txt_img,1/(2)**(1/2))
        three_txt_img=resizeimg(three_txt_img,1/(2)**(1/2))
        four_txt_img=resizeimg(four_txt_img,1/(2)**(1/2))
        five_txt_img=resizeimg(five_txt_img,1/(2)**(1/2))
        six_txt_img=resizeimg(six_txt_img,1/(2)**(1/2))

        toss_rules_string_1="Choose odd or even"
        toss_rules_string_2="Choose any number"
        toss_rules_string_3= "If sum of both player hands is same as choice, you win"
        toss_rules_img_1=rules_fOnt.render(toss_rules_string_1,aa,blue)
        toss_rules_img_2=rules_fOnt.render(toss_rules_string_2,aa,blue)
        toss_rules_img_3=rules_fOnt.render(toss_rules_string_3,aa,blue)
        game_rules_string_1="Player hand is on Left Hand Side"
        game_rules_string_2="Two innings match"
        game_rules_string_3="Each player has two wickets"
        game_rules_string_4="If both players play same move, batsman is out"
        game_rules_string_5="Else batsman's move adds to their score"
        game_rules_string_6="Game's aim is to score higher than opponent"
        game_rules_img_1=rules_fOnt.render(game_rules_string_1,aa,blue)
        game_rules_img_2=rules_fOnt.render(game_rules_string_2,aa,blue)
        game_rules_img_3=rules_fOnt.render(game_rules_string_3,aa,blue)
        game_rules_img_4=rules_fOnt.render(game_rules_string_4,aa,blue)
        game_rules_img_5=rules_fOnt.render(game_rules_string_5,aa,blue)
        game_rules_img_6=rules_fOnt.render(game_rules_string_6,aa,blue)

        screen.blit(one_txt_img,(160,30))
        screen.blit(two_txt_img,(160,140))
        screen.blit(three_txt_img,(160,245))
        screen.blit(four_txt_img,(160,360))
        screen.blit(five_txt_img,(160,480))
        screen.blit(six_txt_img,(160,600))
        screen.blit(rules_txt_img,(580,30))
        screen.blit(toss_txt_img,(590,158))
        screen.blit(toss_rules_img_1,(590,230))
        screen.blit(toss_rules_img_2,(590,260))
        screen.blit(toss_rules_img_3,(590,290))
        screen.blit(game_txt_img,(590,340))
        screen.blit(game_rules_img_1,(590,410))
        screen.blit(game_rules_img_2,(590,445))
        screen.blit(game_rules_img_3,(590,480))
        screen.blit(game_rules_img_4,(590,515))
        screen.blit(game_rules_img_5,(590,550))
        screen.blit(game_rules_img_6,(590,585))
        #back button
        back_button=pygame.image.load('back blue.png')
        back_button=resizeimg(back_button,1/2)
        mousex,mousey=pygame.mouse.get_pos()
        
        screen.blit(back_button,(1100,630))
        pygame.display.update()
        while mousex>=1100 and mousex<=1260 and mousey>=630 and mousey<=694.20:
            mousex,mousey=pygame.mouse.get_pos()
            back_button=pygame.image.load('back red.png')
            back_button=resizeimg(back_button,1/2)
            screen.blit(back_button,(1100,630))
            pygame.display.update()
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    rules_running=False
                    startscreen=True
                    break

    #toss
    while toss:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                toss = False
                running = False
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
                    fpsClock.tick(fps)
                    break
            if not br:
                pygame.time.delay(100)
                break
        
    #for even
        while mousex<=1122 and mousex>=680 and mousey>=358 and mousey<=506:
            even=pygame.image.load('even red.png')
            screen.blit(even,(680,360))
            pygame.display.update()
            mousex,mousey=pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    br=False
                    toss_even=True
                    tossselectscreen=True
                    fpsClock.tick(fps)
                    break
            if not br:
                pygame.time.delay(100)
                break

    #tossselectscreen
        while tossselectscreen:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    tossselectscreen = False
                    running = False
                    toss = False
                    pygame.quit()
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
                    if event.type==pygame.MOUSEBUTTONDOWN:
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
                    if event.type==pygame.MOUSEBUTTONDOWN:
                        tossselectscreen=False
                        tossing=True
                        player_choice=3
                        break
                if not tossselectscreen:
                    break
        #for four
            while mousex<=276 and mousex>=117 and mousey>=426 and mousey<=590:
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
                    if event.type==pygame.MOUSEBUTTONDOWN:
                        tossselectscreen=False
                        tossing=True
                        player_choice=4
                        break
                if not tossselectscreen:
                    break
        #for five
            while mousex<=744 and mousex>=508 and mousey>=426 and mousey<=590:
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
                    if event.type==pygame.MOUSEBUTTONDOWN:
                        tossselectscreen=False
                        tossing=True
                        player_choice=5
                        break
                if not tossselectscreen:
                    break
        #for six
            while mousex<=1126 and mousex>=971 and mousey>=426 and mousey<=590:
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
                    if event.type==pygame.MOUSEBUTTONDOWN:
                        tossselectscreen=False
                        player_choice=6
                        tossing=True
                        break
                if not tossselectscreen:
                    fpsClock.tick(fps)
                    break
            pygame.display.update()
        cpu_choice=random.randint(1,6)
    #tossing
        while tossing:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    quit()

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
                        pygame.quit()
                        quit()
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
                            pygame.time.delay(100)
                            break
                        if event.type==pygame.QUIT:
                            pygame.quit()
                            quit()

                            break

        
    #select bat or ball
        '''BAT IS THE VARIABLE HAVING PLAYER CHOICE'''
        while batballchoice:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    quit()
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
                            selectscreen=True
                            break
                        if event.type==pygame.MOUSEBUTTONDOWN:
                            batballchoice=False
                            toss=False
                    if not batballchoice:
                        pygame.time.delay(100)
                        break
                
                while mousex<=1122 and mousex>=680 and mousey>=358 and mousey<=506:
                    ball=pygame.image.load('ball red.png')
                    screen.blit(ball,(680,360))
                    pygame.display.update()
                    mousex,mousey=pygame.mouse.get_pos()
                    for event in pygame.event.get():
                        if event.type==pygame.MOUSEBUTTONDOWN:
                            batballchoice=False
                            bat=False
                            toss=False
                            selectscreen=True
                            break
                        if event.type==pygame.QUIT:
                            batballchoice=False
                            toss=False
                            break
                    if not batballchoice:
                        pygame.time.delay(100)
                        break
                pygame.display.update()
            else:
                screen.fill(pygame.Color(0,0,0))

                if not bat:
                    cpu_bat_img=pygame.image.load('opponent batting.png')
                else:
                    cpu_bat_img=pygame.image.load('opponent ball.png')
                tonext=True
                screen.blit(cpu_bat_img,(50,50))
                pygame.display.update()
                while tonext:
                    for event in pygame.event.get():
                        if event.type==pygame.QUIT:
                            pygame.quit()
                            quit()
                        if event.type==pygame.MOUSEBUTTONDOWN:
                            selectscreen=True
                            toss=False
                            batballchoice=False
                            break
                    if not batballchoice:
                        pygame.time.delay(100)
                        break
    #end of toss

    #select screen
    while selectscreen:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                break
        screen.fill(pygame.Color(0,0,0))
        #getting x and y coordinates of mouse
        mousex,mousey=pygame.mouse.get_pos()

        #game information
        if bat:
        #mgn img player is batting/bowling status of player
            mgn_img_player=pygame.image.load('batting.png')
        else:
            mgn_img_player=pygame.image.load('bowling.png')
        if firstinnings:
            innings_img=pygame.image.load('1st innings.png')
            score_txt=fOnt.render('score= '+str(score),aa,blue)
        else:
            innings_img=pygame.image.load('2nd innings.png')
            score_txt=fOnt.render('score= '+str(score),aa,blue)
            target_score_txt=fOnt.render('target= '+str(target_score),aa,blue)
            screen.blit(target_score_txt,(1100,40))
        innings_img=resizeimg(innings_img,1/2)
        mgn_img_player=resizeimg(mgn_img_player,1/2)
        #
        screen.blit(score_txt,(1100,10))
        screen.blit(innings_img,(0,0))
        screen.blit(mgn_img_player,(450,0))
        #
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
            screen.blit(score_txt,(1100,10))
            screen.blit(innings_img,(0,0))
            screen.blit(mgn_img_player,(450,0))
            if not firstinnings:
                screen.blit(target_score_txt,(1100,40))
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
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1]-10,2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1],2,30)
            five(screen,blue,c_five[0],c_five[1],2,30)
            six(screen,blue,c_six[0],c_six[1],2,30) 
            screen.blit(score_txt,(1100,10))
            screen.blit(innings_img,(0,0))
            screen.blit(mgn_img_player,(450,0))
            if not firstinnings:
                screen.blit(target_score_txt,(1100,40))
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    selectscreen=False
                    player_choice=2
                    break
            if not selectscreen:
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
            screen.blit(score_txt,(1100,10))
            screen.blit(innings_img,(0,0))
            screen.blit(mgn_img_player,(450,0))
            if not firstinnings:
                screen.blit(target_score_txt,(1100,40))
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    selectscreen=False
                    player_choice=3
                    break
            if not selectscreen:
                break
        #for four
        while mousex<=276 and mousex>=117 and mousey>=426 and mousey<=590:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill(pygame.Color(0,0,0))
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1],2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1]-10,2,30)
            five(screen,blue,c_five[0],c_five[1],2,30)
            six(screen,blue,c_six[0],c_six[1],2,30)  
            screen.blit(score_txt,(1100,10))
            screen.blit(innings_img,(0,0))
            screen.blit(mgn_img_player,(450,0))
            if not firstinnings:
                screen.blit(target_score_txt,(1100,40))
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    selectscreen=False
                    player_choice=4
                    break
            if not selectscreen:
                break
        #for five
        while mousex<=744 and mousex>=508 and mousey>=426 and mousey<=590:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill(pygame.Color(0,0,0))
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1],2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1],2,30)
            five(screen,blue,c_five[0],c_five[1]-10,2,30)
            six(screen,blue,c_six[0],c_six[1],2,30) 
            screen.blit(score_txt,(1100,10))
            screen.blit(innings_img,(0,0))
            screen.blit(mgn_img_player,(450,0))
            if not firstinnings:
                screen.blit(target_score_txt,(1100,40)) 
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    selectscreen=False
                    player_choice=5
                    break
            if not selectscreen:
                break
        #for six
        while mousex<=1126 and mousex>=971 and mousey>=426 and mousey<=590:
            mousex,mousey=pygame.mouse.get_pos()
            screen.fill(pygame.Color(0,0,0))
            one(screen,blue,c_one[0],c_one[1],2,30)
            two(screen,blue,c_two[0],c_two[1],2,30)
            three(screen,blue,c_three[0],c_three[1],2,30)
            four(screen,blue,c_four[0],c_four[1],2,30)
            five(screen,blue,c_five[0],c_five[1],2,30)
            six(screen,blue,c_six[0],c_six[1]-10,2,30)
            screen.blit(score_txt,(1100,10))
            screen.blit(innings_img,(0,0))
            screen.blit(mgn_img_player,(450,0))  
            if not firstinnings:
                screen.blit(target_score_txt,(1100,40))
            pygame.display.update()     
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    selectscreen=False
                    player_choice=6
                    break
            if not selectscreen:
                break
        if not selectscreen:
            playing=True
            cpu_choice=random.randint(1,6)
            #some constants were change while tossing
            rep_c=0
            rep_c_half=0

            break
        pygame.display.update()
    #end of player selection

    #after player choice
    while playing:
    #quitting
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                playing = False
                running=False
        '''fist animation'''
        while rep_c<rep:
            #200 is velo_y
            playing=combinedfistmotion(screen,fps,fpsClock,250,t,50)
            if not playing and playing != None:
                break
            elif playing == False:
                running=False
            rep_c+=1

        #to avoid closing window after animation
        if playing == None:
            playing = True


        '''half rep animation'''
        #1 half rep(starts from intial pos. and goes upto farthest displacement)
        while rep_c_half<1:
            playing=combinedfistmotion(screen,fps,fpsClock,250,t_half,50)
            if not playing and playing != None:
                break
            elif playing == False:
                running = False
            rep_c_half+=1

        if playing == None:
            playing = True
        while playing:
            screen.fill((0,0,0))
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
            pygame.display.update()
            if player_choice==cpu_choice:
                if firstinnings:
                    target_score=score+1
                    score=0
                    if bat:
                        playing_img=pygame.image.load('out red.png')
                    else:
                        playing_img=pygame.image.load('out blue.png')
                    bat=not bat
                    firstinnings=False
                    screen.blit(playing_img,(220,540))
                    pygame.display.update()
                    tonext=True
                    while tonext:
                        for event in pygame.event.get():
                            if event.type==pygame.MOUSEBUTTONDOWN:
                                end_of_innings=True
                                tonext=False
                            if event.type==pygame.QUIT:
                                running=False
                                playing=False
                                end_of_innings=False
                                tonext=False
                                break
                    #end of innings screen
                    while end_of_innings:
                        screen.fill(pygame.Color(0,0,0))
                        for event in pygame.event.get():
                            if event.type==pygame.QUIT:
                                running=False
                                end_of_innings=False
                                playing=False
                                break
                            if event.type==pygame.MOUSEBUTTONDOWN:
                                end_of_innings=False
                                playing=False
                                selectscreen=True
                        innings_end_img=pygame.image.load('end of innings.png')
                        target_txt=fOnt.render('TARGET= '+str(target_score)+' RUNS',aa,pygame.Color(208,44,44))
                        screen.blit(innings_end_img,(150,200))
                        screen.blit(target_txt,(200,400))
                        pygame.display.update()
                        tonext=True
                        while tonext:
                            for event in pygame.event.get():
                                if event.type==pygame.MOUSEBUTTONDOWN:
                                    tonext=False
                                    end_of_innings=False
                                    playing=False
                                    selectscreen=True
                                if event.type==pygame.QUIT:
                                    tonext=False
                                    end_of_innings=False
                                    playing=False
                                    running=False

                else:
                    if bat and score<target_score:
                        playing_img=pygame.image.load('lose.png')
                    elif bat and score>=target_score:
                        playing_img=pygame.image.load('win.png')
                    elif not bat and score<target_score:
                        playing_img=pygame.image.load('win.png')
                    elif not bat and score>=target_score:
                        playing_img=pygame.image.load('lose.png')
                    else:
                        playing_img=pygame.image.load('draw.png')
                    screen.blit(playing_img,(220,540))
                    pygame.display.update()
                    tonext=True
                    while tonext:
                        for event in pygame.event.get():
                            if event.type==pygame.QUIT:
                                pygame.quit()
                            if event.type==pygame.MOUSEBUTTONDOWN:
                                tonext=False
                                end_screen=True
#END SCREEN
                                while end_screen:
                                    screen.fill(pygame.Color(0,0,0))
                                    for event in pygame.event.get():
                                        if event.type==pygame.QUIT:
                                            pygame.quit()
                                            break
                                    mousex,mousey=pygame.mouse.get_pos()

                                    quit_button= pygame.image.load('quit blue.png')
                                    replay_button=pygame.image.load('replay blue.png')
                                    screen.blit(quit_button,(694.20,360))
                                    screen.blit(replay_button,(130,360))
                                    screen.blit(playing_img,(220,120))
                                    pygame.display.update()
                                #hovering
                                    while mousex>=130 and mousex<=625 and mousey>=358 and mousey<=495:
                                        replay_button=pygame.image.load('replay red.png')
                                        screen.blit(replay_button,(130,360))
                                        pygame.display.update()
                                        mousex,mousey=pygame.mouse.get_pos()
                                        for event in pygame.event.get():
                                            if event.type==pygame.QUIT:
                                                pygame.quit()
                                            elif event.type == pygame.MOUSEBUTTONDOWN:
                                                end_screen=False
                                                startscreen = True
                                                selectscreen=False
                                                toss=False
                                                running = True
                                                br=True
                                                tossselectscreen=False
                                                tossing=False
                                                batballchoice=False
                                                firstinnings=True
                                                tonext=False
                                                playing=False
                                                score=0
                                                target_score=0
                                                rep_c=0
                                                rep_c_half=0
                                                break
                                        if not end_screen:
                                            break
                                    while mousex>=694.20 and mousex<=1010 and mousey>=360 and mousey<=485:
                                        quit_button=pygame.image.load('quit red.png')
                                        screen.blit(quit_button,(694.20,360))
                                        pygame.display.update()
                                        mousex,mousey=pygame.mouse.get_pos()
                                        for event in pygame.event.get():
                                            if event.type==pygame.QUIT:
                                                pygame.quit()
                                            elif event.type == pygame.MOUSEBUTTONDOWN:
                                                pygame.quit()
                                                break
                                        if not end_screen:
                                            break

            

            else:
                if bat:
                    score+=player_choice
                    playing_img_number=player_choice
                else:
                    score+=cpu_choice
                    playing_img_number=cpu_choice
                if playing_img_number==1:
                    playing_img=pygame.image.load('1 run.png')
                elif playing_img_number==2:
                    playing_img=pygame.image.load('2 runs.png')
                elif playing_img_number==3:
                    playing_img=pygame.image.load('3 runs.png')
                elif playing_img_number==4:
                    playing_img=pygame.image.load('4 runs.png')
                elif playing_img_number==5:
                    playing_img=pygame.image.load('5 runs.png')
                elif playing_img_number==6:
                    playing_img=pygame.image.load('6 runs.png')
                if not firstinnings:
                    screen.blit(target_score_txt,(1100,40))
                score_txt=fOnt.render('score= '+str(score),aa,blue)
                screen.blit(score_txt,(1100,10))
                screen.blit(playing_img,(220,540))
                
                pygame.display.update()
                fpsClock.tick(fps)
                tonext=True
                while tonext:
                    for event in pygame.event.get():
                        if event.type==pygame.MOUSEBUTTONDOWN:
                            playing=False
                            selectscreen=True
                            tonext = False
                            pygame.time.delay(100)
                            pygame.event.clear()
                        if event.type==pygame.QUIT:
                            playing=False
                            tonext=False
                            selectscreen=False
                            toss=False
                            running=False
                            break
            
            if not firstinnings and score>=target_score:
                if bat:
                    playing_img=pygame.image.load('win.png')
                else:
                    playing_img=pygame.image.load('lose.png')
                tonext=True
                while tonext:
                    pygame.display.update()
                    for event in pygame.event.get():
                        if event.type==pygame.QUIT:
                            tonext=False
                            running=False
                            playing=False
                        elif event.type==pygame.MOUSEBUTTONDOWN:
                            tonext=False
                            end_screen=True
                            break
#END SCREEN  
                while end_screen:
                    screen.fill(pygame.Color(0,0,0))
                    for event in pygame.event.get():
                        if event.type==pygame.QUIT:
                            pygame.quit()
                            break
                    mousex,mousey=pygame.mouse.get_pos()

                    quit_button= pygame.image.load('quit blue.png')
                    replay_button=pygame.image.load('replay blue.png')
                    screen.fill(pygame.Color(0,0,0))
                    screen.blit(playing_img,(220,120))
                    screen.blit(quit_button,(694.20,360))
                    screen.blit(replay_button,(130,360))
                    pygame.display.update()
                #hovering
                    while mousex>=130 and mousex<=625 and mousey>=358 and mousey<=495:
                        replay_button=pygame.image.load('replay red.png')
                        screen.blit(replay_button,(130,360))
                        pygame.display.update()
                        mousex,mousey=pygame.mouse.get_pos()
                        for event in pygame.event.get():
                            if event.type==pygame.QUIT:
                                pygame.quit()
                            elif event.type == pygame.MOUSEBUTTONDOWN:
                                end_screen=False
                                startscreen = True
                                selectscreen=False
                                toss=False
                                running = True
                                br=True
                                tossselectscreen=False
                                tossing=False
                                batballchoice=False
                                firstinnings=True
                                tonext=False
                                playing=False
                                score=0
                                target_score=0
                                rep_c=0
                                rep_c_half=0
                                break
                        if not end_screen:
                            break
                    while mousex>=694.20 and mousex<=1010 and mousey>=360 and mousey<=485:
                        quit_button=pygame.image.load('quit red.png')
                        screen.blit(quit_button,(694.20,360))
                        pygame.display.update()
                        mousex,mousey=pygame.mouse.get_pos()
                        for event in pygame.event.get():
                            if event.type==pygame.QUIT:
                                pygame.quit()
                            elif event.type == pygame.MOUSEBUTTONDOWN:
                                pygame.quit()
                                break
                        if not end_screen:
                            break



pygame.quit()
quit()