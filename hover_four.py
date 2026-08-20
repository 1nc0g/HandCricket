#hover four
from one import one
from three import three
from two import two
from five import five
from six import six
import pygame
from pyco import pyco
def hoverfour(screen,fps,fpsClock):
    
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
        vec1 = pygame.Vector2(pyco(1.025,2.11,c_four[0],cy_2-k,mag))
        vec2 = pygame.Vector2(pyco(2.07,1.0857,c_four[0],cy_2-k,mag))
        vec3 = pygame.Vector2(pyco(2.07,0.5225,c_four[0],cy_2-k,mag))
        #
        vec4 = pygame.Vector2(pyco(0.59,1.4,c_four[0],cy_2-k,mag))
        vec5 = pygame.Vector2(pyco(0.59,0.988,c_four[0],cy_2-k,mag))
        vec6 = pygame.Vector2(pyco( 3.93 , -0.063 ,c_four[0],cy_2-k,mag))
        vec7 = pygame.Vector2(pyco( 3.93 , -0.809 ,c_four[0],cy_2-k,mag))
        vec8 = pygame.Vector2(pyco( 3.341 , -1.0474 ,c_four[0],cy_2-k,mag))
        vec9=pygame.Vector2(pyco(0.857,-0.193,c_four[0],cy_2-k,mag))
        vec10=pygame.Vector2(pyco(3.357,-1.715,c_four[0],cy_2-k,mag))
        vec11=pygame.Vector2(pyco(3.357,-2.3,c_four[0],cy_2-k,mag))
        vec12=pygame.Vector2(pyco(2.785,-2.59,c_four[0],cy_2-k,mag))
        vec13=pygame.Vector2(pyco(0.541,-1.295,c_four[0],cy_2-k,mag))
        vec14=pygame.Vector2(pyco(2.3,-3.17,c_four[0],cy_2-k,mag))
        vec15=pygame.Vector2(pyco(2.3,-3.541,c_four[0],cy_2-k,mag))
        vec16=pygame.Vector2(pyco(1.679,-3.853,c_four[0],cy_2-k,mag))
        #
        vec17=pygame.Vector2(pyco(-0.27,-1.409-1.12,c_four[0],cy_2-k,mag))
        vec18=pygame.Vector2(pyco(-2.187,0.446-1.12,c_four[0],cy_2-k,mag))
        vec19=pygame.Vector2(pyco(-2.187,1.32-1.12,c_four[0],cy_2-k,mag))
        #
        vec20=pygame.Vector2(pyco(-2.187,0.94-1.12,c_four[0],cy_2-k,mag))
        vec21=pygame.Vector2(pyco(-3.214,2-1.12,c_four[0],cy_2-k,mag))
        vec22=pygame.Vector2(pyco(-3.217,2.823-1.12,c_four[0],cy_2-k,mag))
        vec23=pygame.Vector2(pyco(-1.96,4.08-1.12,c_four[0],cy_2-k,mag))
        vec24=pygame.Vector2(pyco(-1.074,4.08-1.12,c_four[0],cy_2-k,mag))
        vec25=pygame.Vector2(pyco(-0.26,3.232-1.12,c_four[0],cy_2-k,mag))
        vec26=pygame.Vector2(pyco(-0.71,2.11,c_four[0],cy_2-k,mag))
        #
        vec27=pygame.Vector2(pyco(0.332,-2.439,c_four[0],cy_2-k,mag))
        vec28=pygame.Vector2(pyco(0.88,-3.397,c_four[0],cy_2-k,mag))
        vec29=pygame.Vector2(pyco(0.742,-0.279,c_four[0],cy_2-k,mag))
        vec30=pygame.Vector2(pyco(0.88,-3.56,c_four[0],cy_2-k,mag))
        vec31=pygame.Vector2(pyco(0.481,-3.856,c_four[0],cy_2-k,mag))
        #
        vec32=pygame.Vector2(pyco(0.489,-1.4011,c_four[0],cy_2-k,mag))
        pygame.draw.line(screen,color,vec1,vec2,lw)
        pygame.draw.line(screen,color,vec2,vec3,lw)
        pygame.draw.line(screen,color,vec4,vec5,lw)
        pygame.draw.line(screen,color,vec5,vec6,lw)
        pygame.draw.line(screen,color,vec6,vec7,lw)
        pygame.draw.line(screen,color,vec7,vec8,lw)
        pygame.draw.line(screen,color,vec8,vec9,lw)
        pygame.draw.line(screen,color,vec9,vec29,lw)
        pygame.draw.line(screen,color,vec29,vec10,lw)
        pygame.draw.line(screen,color,vec10,vec11,lw)
        pygame.draw.line(screen,color,vec11,vec12,lw)
        pygame.draw.line(screen,color,vec12,vec13,lw)
        pygame.draw.line(screen,color,vec13,vec32,lw)
        pygame.draw.line(screen,color,vec32,vec14,lw)
        pygame.draw.line(screen,color,vec14,vec15,lw)
        pygame.draw.line(screen,color,vec15,vec16,lw)
        pygame.draw.line(screen,color,vec16,vec27,lw)
        pygame.draw.line(screen,color,vec17,vec18,lw)
        pygame.draw.line(screen,color,vec18,vec19,lw)
        pygame.draw.line(screen,color,vec20,vec21,lw)
        pygame.draw.line(screen,color,vec21,vec22,lw)
        pygame.draw.line(screen,color,vec22,vec23,lw)
        pygame.draw.line(screen,color,vec23,vec24,lw)
        pygame.draw.line(screen,color,vec24,vec25,lw)
        pygame.draw.line(screen,color,vec26,vec1,lw)
        pygame.draw.line(screen,color,vec27,vec28,lw)
        pygame.draw.line(screen,color,vec28,vec30,lw)
        pygame.draw.line(screen,color,vec30,vec31,lw)
        pygame.draw.line(screen,color,vec31,vec17,lw)
        one(screen,color,c_one[0],c_one[1],lw,mag)
        three(screen,color,c_three[0],c_three[1],lw,mag)
        two(screen,color,c_two[0],c_two[1],lw,mag)
        five(screen,color,c_five[0],c_five[1],lw,mag)
        six(screen,color,c_six[0],c_six[1],lw,mag)
        pygame.display.update()
        fpsClock.tick(fps)

        '''to avoid lag while quiting'''
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                return(False)