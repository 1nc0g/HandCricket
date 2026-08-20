'''end of innings'''
import pygame
#initiate program
pygame.init()
pygame.font.init()

#creating a window
screen = pygame.display.set_mode((1280,720))
#font
fontstyle='Calibri'
fOnt = pygame.font.SysFont(fontstyle,60)
#aa is antialias off or on
aa=True
target_score=0
end_of_innings=True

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
            if event.type==pygame.QUIT:
                tonext=False
                end_of_innings=False
                playing=False
                running=False

