#testingwithblit
import pygame
from pyco import pyco
from fistmotion_function import fistmotion
from reflected_fist_motion import reflectedfistmotion

screen = pygame.display.set_mode((1280,720))
fps = 60
fpsClock = pygame.time.Clock()
t = range(0,180)
white = pygame.Color(255,255,255)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
    screen.blit(fistmotion(screen,fps,fpsClock,200,t))
    screen.blit(reflectedfistmotion(screen,fps,fpsClock,200,t))