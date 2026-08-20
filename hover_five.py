#hover five
from one import one
from three import three
from two import two
from four import four
from six import six
import pygame
from pyco import pyco
from rflxn import rflxn
def hoverfive(screen,fps,fpsClock):
    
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
    #constants
    k=0
    mag=30
    velo_y=100
    lw=1
    t=range(30)
    color = pygame.Color(114,211,254)   

    for i in t:
        screen.fill(pygame.Color(0,0,0))
        k=velo_y*(i/fps)
        vec1=pygame.Vector2(pyco(0,1.569,c_five[0],cy_2-k,mag))
        vec2=pygame.Vector2(pyco(-3.775,-2.13,c_five[0],cy_2-k,mag))
        vec3=pygame.Vector2(pyco(-3.775,-2.7825,c_five[0],cy_2-k,mag))
        vec4=pygame.Vector2(pyco(-3.055,-3.021,c_five[0],cy_2-k,mag))
        vec5=pygame.Vector2(pyco(-2.804,-2.895,c_five[0],cy_2-k,mag))
        vec6=pygame.Vector2(pyco(-1.06,-0.88,c_five[0],cy_2-k,mag))
        vec7=pygame.Vector2(pyco(-2.804,-2.596,c_five[0],cy_2-k,mag))
        vec8=pygame.Vector2(pyco(-2.804,-3.23,c_five[0],cy_2-k,mag))
        vec9=pygame.Vector2(pyco(-2.13,-3.476,c_five[0],cy_2-k,mag))
        vec10=pygame.Vector2(pyco(-1.5,-2.94,c_five[0],cy_2-k,mag))
        vec11=pygame.Vector2(pyco(-0.013,-1.23,c_five[0],cy_2-k,mag))
        vec12=pygame.Vector2(pyco(-1.5,-2.751,c_five[0],cy_2-k,mag))
        vec13=pygame.Vector2(pyco(-1.5,-3.39,c_five[0],cy_2-k,mag))
        vec14=pygame.Vector2(pyco(-0.962,-3.56,c_five[0],cy_2-k,mag))
        vec15=pygame.Vector2(pyco(-0.23,-2.933,c_five[0],cy_2-k,mag))
        vec16=pygame.Vector2(pyco(0.91,-1.533,c_five[0],cy_2-k,mag))
        vec17=pygame.Vector2(pyco(-0.23,-2.7,c_five[0],cy_2-k,mag))
        vec18=pygame.Vector2(pyco(-0.23,-3.16,c_five[0],cy_2-k,mag))
        vec19=pygame.Vector2(pyco(0.214,-3.315,c_five[0],cy_2-k,mag))
        vec20=pygame.Vector2(pyco(3.28,-0.29,c_five[0],cy_2-k,mag))
        vec21=pygame.Vector2(pyco(3.28,0.653,c_five[0],cy_2-k,mag))
        vec22=pygame.Vector2(pyco(3.28,0.178,c_five[0],cy_2-k,mag))
        vec23=pygame.Vector2(pyco(4.472,1.315,c_five[0],cy_2-k,mag))
        vec24=pygame.Vector2(pyco(4.472,2.284,c_five[0],cy_2-k,mag))
        vec25=pygame.Vector2(pyco(2.316,3.104,c_five[0],cy_2-k,mag))
        vec26=pygame.Vector2(pyco(1.51,2.56,c_five[0],cy_2-k,mag))
        vec27=pygame.Vector2(pyco(-0.43,2.56,c_five[0],cy_2-k,mag))
        vec28=pygame.Vector2(pyco(-1.65,1.37,c_five[0],cy_2-k,mag))
        vec29=pygame.Vector2(pyco(-1.65,0.76,c_five[0],cy_2-k,mag))
        vec30=pygame.Vector2(pyco(-1.057,0.53277,c_five[0],cy_2-k,mag))

        #reflected vectors
        #t2 contains values of a, b and c for mirror given by ax+by+c=0 respectively
        t2=(-1,0,c_five[0])
        vec1 = pygame.Vector2(rflxn(vec1,t2))
        vec2 = pygame.Vector2(rflxn(vec2,t2))
        vec3 = pygame.Vector2(rflxn(vec3,t2))
        vec4 = pygame.Vector2(rflxn(vec4,t2))
        vec5 = pygame.Vector2(rflxn(vec5,t2))
        vec6 = pygame.Vector2(rflxn(vec6,t2))
        vec7 = pygame.Vector2(rflxn(vec7,t2))
        vec8 = pygame.Vector2(rflxn(vec8,t2))
        vec9 = pygame.Vector2(rflxn(vec9,t2))
        vec10 = pygame.Vector2(rflxn(vec10,t2))
        vec11 = pygame.Vector2(rflxn(vec11,t2))
        vec12 = pygame.Vector2(rflxn(vec12,t2))
        vec13 = pygame.Vector2(rflxn(vec13,t2))
        vec14 = pygame.Vector2(rflxn(vec14,t2))
        vec15 = pygame.Vector2(rflxn(vec15,t2))
        vec16 = pygame.Vector2(rflxn(vec16,t2))
        vec17 = pygame.Vector2(rflxn(vec17,t2))
        vec18 = pygame.Vector2(rflxn(vec18,t2))
        vec19 = pygame.Vector2(rflxn(vec19,t2))
        vec20 = pygame.Vector2(rflxn(vec20,t2))
        vec21 = pygame.Vector2(rflxn(vec21,t2))
        vec22 = pygame.Vector2(rflxn(vec22,t2))
        vec23 = pygame.Vector2(rflxn(vec23,t2))
        vec24 = pygame.Vector2(rflxn(vec24,t2))
        vec25 = pygame.Vector2(rflxn(vec25,t2))
        vec26 = pygame.Vector2(rflxn(vec26,t2))
        vec27 = pygame.Vector2(rflxn(vec27,t2))
        vec28 = pygame.Vector2(rflxn(vec28,t2))
        vec29 = pygame.Vector2(rflxn(vec29,t2))
        vec30 = pygame.Vector2(rflxn(vec30,t2))

        #
        pygame.draw.line(screen,color,vec1,vec2,lw)
        pygame.draw.line(screen,color,vec2,vec3,lw)
        pygame.draw.line(screen,color,vec3,vec4,lw)
        pygame.draw.line(screen,color,vec4,vec5,lw)
        pygame.draw.line(screen,color,vec6,vec7,lw)
        pygame.draw.line(screen,color,vec7,vec8,lw)
        pygame.draw.line(screen,color,vec8,vec9,lw)
        pygame.draw.line(screen,color,vec9,vec10,lw)
        pygame.draw.line(screen,color,vec11,vec12,lw)
        pygame.draw.line(screen,color,vec12,vec13,lw)
        pygame.draw.line(screen,color,vec13,vec14,lw)
        pygame.draw.line(screen,color,vec14,vec15,lw)
        pygame.draw.line(screen,color,vec16,vec17,lw)
        pygame.draw.line(screen,color,vec17,vec18,lw)
        pygame.draw.line(screen,color,vec18,vec19,lw)
        pygame.draw.line(screen,color,vec19,vec20,lw)
        pygame.draw.line(screen,color,vec20,vec21,lw)
        pygame.draw.line(screen,color,vec21,vec22,lw)
        pygame.draw.line(screen,color,vec22,vec23,lw)
        pygame.draw.line(screen,color,vec23,vec24,lw)
        pygame.draw.line(screen,color,vec24,vec25,lw)
        pygame.draw.line(screen,color,vec25,vec26,lw)
        pygame.draw.line(screen,color,vec26,vec27,lw)
        pygame.draw.line(screen,color,vec27,vec28,lw)
        pygame.draw.line(screen,color,vec28,vec29,lw)
        pygame.draw.line(screen,color,vec29,vec30,lw)
        one(screen,color,c_one[0],c_one[1],lw,mag)
        three(screen,color,c_three[0],c_three[1],lw,mag)
        two(screen,color,c_two[0],c_two[1],lw,mag)
        four(screen,color,c_four[0],c_four[1],lw,mag)
        six(screen,color,c_six[0],c_six[1],lw,mag)
        pygame.display.update()
        fpsClock.tick(fps)

        '''to avoid lag while quiting'''
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                return(False)
