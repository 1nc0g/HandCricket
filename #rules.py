#rules
import pygame
from one import one
from two import two
from three import three
from four import four
from five import five
from six import six
from resizeimg import resizeimg

#initiate program
pygame.init()
pygame.font.init()

#creating a window
screen = pygame.display.set_mode((1280,720))
#font
fontstyle='Calibri'
rules_fOnt = pygame.font.SysFont(fontstyle,30)
#aa is antialias off or on
aa=True
blue = pygame.Color(114,211,254)
rules=True

#rules
while rules:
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
    screen.blit(rules_fOnt.render(str(mousex)+','+str(mousey),aa,pygame.Color(255,255,255)),(0,0))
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
                rules=False
                startscreen=True
                break