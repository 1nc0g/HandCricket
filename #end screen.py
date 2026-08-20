'''end screen'''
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
end_screen=True

while end_screen:
    screen.fill(pygame.Color(0,0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            end_screen=False
            break
    mousex,mousey=pygame.mouse.get_pos()

    quit_button= pygame.image.load('quit blue.png')
    replay_button=pygame.image.load('replay blue.png')
    mouseloc=fOnt.render(str(mousex)+','+str(mousey),aa,pygame.Color(208,44,44))
    screen.blit(quit_button,(694.20,360))
    screen.blit(replay_button,(130,360))
    screen.blit(mouseloc,(0,0))
    pygame.display.update()
#hovering
    while mousex>=130 and mousex<=625 and mousey>=358 and mousey<=495:
        replay_button=pygame.image.load('replay red.png')
        screen.blit(replay_button,(130,360))
        pygame.display.update()
        mousex,mosuey=pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                end_screen=False
                toss=True
                startscreen = True
                selectscreen=False
                running = True
                br=True
                tossselectscreen=False
                tossing=False
                batballchoice=False
                firstinnings=True
                break
        if not end_screen:
            break
    while mousex>=694.20 and mousex<=1010 and mousey>=360 and mousey<=485:
        quit_button=pygame.image.load('quit red.png')
        screen.blit(quit_button,(694.20,360))
        pygame.display.update()
        mousex,mosuey=pygame.mouse.get_pos()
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
