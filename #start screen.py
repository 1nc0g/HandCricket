'''start screen'''
import pygame
#initiate program
pygame.init()
pygame.font.init()

#creating a window
screen = pygame.display.set_mode((1280,720))

#clock
fps = 60
fpsClock = pygame.time.Clock()
#font
fontstyle='Calibri'
fOnt = pygame.font.SysFont(fontstyle,30)
#aa is antialias off or on
aa=True
startscreen = True
while startscreen:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            startscreen = False
            break
    screen.fill(pygame.Color(0,0,0))
    #getting x and y coordinates of mouse

    mousex,mousey=pygame.mouse.get_pos()

    #hovering mouse over text
    screen.blit(fOnt.render(str(mousex)+','+str(mousey),aa,pygame.Color(255,255,255)),(0,0))
    #displaying text on screen
    img = pygame.image.load('Handcricket_text.png')
    screen.blit(img,(200,200))
    if mousex>=200 and mousex<=642 and mousey<=512 and mousey>=360:
        strt = pygame.image.load('start red.png')
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONDOWN:
                startscreen=False
                running=True
                break
    else:
        strt=pygame.image.load('start blue.png')
    if mousex<=1122 and mousex>=680 and mousey>=358 and mousey<=506:
        rules=pygame.image.load('rules red.png')
    else:
        rules=pygame.image.load('rules blue.png')
    screen.blit(rules,(680,360))
    screen.blit(strt,(200,360))
    pygame.display.update()
    fpsClock.tick(fps)
pygame.quit()
pygame.font.quit()
quit()
