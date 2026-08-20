#hover six
import pygame
from one import one
from two import two
from four import four
from five import five
from three import three
from pyco import pyco
def hoversix(screen,fps,fpsClock):
    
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

        #all vectors for six
        vec1 = pygame.Vector2(pyco(0.667,3.062,c_six[0],cy_2-k,mag))
        vec2 = pygame.Vector2(pyco(1.05,2.69,c_six[0],cy_2-k,mag))
        vec3 = pygame.Vector2(pyco(1.05,1.272,c_six[0],cy_2-k,mag))
    #
        vec4 = pygame.Vector2(pyco(0.29,1.004,c_six[0],cy_2-k,mag))
        vec5 = pygame.Vector2(pyco(1.78,2.651-1.12,c_six[0],cy_2-k,mag))
        vec6 = pygame.Vector2(pyco(2.43,2.021-1.12,c_six[0],cy_2-k,mag))
        vec7 = pygame.Vector2(pyco(2.435,1.22-1.12,c_six[0],cy_2-k,mag))
        vec8 = pygame.Vector2(pyco(0.15,0.409-1.12,c_six[0],cy_2-k,mag))
    #
        vec9= pygame.Vector2(pyco(2.25,1.15-1.12,c_six[0],cy_2-k,mag))
        vec10=pygame.Vector2(pyco(2.25,0.465-1.12,c_six[0],cy_2-k,mag))
        vec11=pygame.Vector2(pyco(0.127,-0.285-1.12,c_six[0],cy_2-k,mag))
    #
        vec12=pygame.Vector2(pyco(2.036,0.389-1.12,c_six[0],cy_2-k,mag))
        vec13=pygame.Vector2(pyco(2.036,-0.172-1.12,c_six[0],cy_2-k,mag))
        vec14=pygame.Vector2(pyco(0.145,-0.84-1.12,c_six[0],cy_2-k,mag))
    #
        vec15=pygame.Vector2(pyco(1.819,-0.249-1.12,c_six[0],cy_2-k,mag))
        vec16=pygame.Vector2(pyco(1.819,-0.67-1.12,c_six[0],cy_2-k,mag))
        vec17=pygame.Vector2(pyco(-0.27,-1.409-1.12,c_six[0],cy_2-k,mag))
        vec18=pygame.Vector2(pyco(-2.187,0.446-1.12,c_six[0],cy_2-k,mag))
        vec19=pygame.Vector2(pyco(-2.187,1.32-1.12,c_six[0],cy_2-k,mag))
    #
        vec20=pygame.Vector2(pyco(-2.187,0.94-1.12,c_six[0],cy_2-k,mag))
        vec21=pygame.Vector2(pyco(-3.214,2-1.12,c_six[0],cy_2-k,mag))
        vec22=pygame.Vector2(pyco(-3.217,2.823-1.12,c_six[0],cy_2-k,mag))
        vec23=pygame.Vector2(pyco(-1.96,4.08-1.12,c_six[0],cy_2-k,mag))
        vec24=pygame.Vector2(pyco(-1.074,4.08-1.12,c_six[0],cy_2-k,mag))
        vec25=pygame.Vector2(pyco(-0.26,3.232-1.12,c_six[0],cy_2-k,mag))
        vec26=pygame.Vector2(pyco(-0.26,2.735,c_six[0],cy_2-k,mag))
    #
        vec27=pygame.Vector2(pyco(0.135,2.351,c_six[0],cy_2-k,mag))
        vec28=pygame.Vector2(pyco(0.135,0.76,c_six[0],cy_2-k,mag))
        vec29=pygame.Vector2(pyco(0.62,0.284,c_six[0],cy_2-k,mag))
        vec30=pygame.Vector2(pyco(1.7,0.665,c_six[0],cy_2-k,mag))
        vec31=pygame.Vector2(pyco(-0.26,1.464,c_six[0],cy_2-k,mag))

        #connencting the position vectors
        pygame.draw.line(screen,color, vec1, vec2, lw)
        pygame.draw.line(screen,color, vec2, vec3, lw)
        pygame.draw.line(screen,color, vec4,vec5, lw)
        pygame.draw.line(screen,color, vec5,vec6, lw)
        pygame.draw.line(screen,color, vec6,vec7, lw)
        pygame.draw.line(screen,color, vec7,vec8, lw)
        pygame.draw.line(screen,color, vec9,vec10,lw)
        pygame.draw.line(screen,color, vec10,vec11, lw)
        pygame.draw.line(screen,color, vec12,vec13, lw)
        pygame.draw.line(screen,color, vec13,vec14, lw)
        pygame.draw.line(screen,color,vec15,vec16, lw)
        pygame.draw.line(screen,color,vec16,vec17, lw)
        pygame.draw.line(screen,color,vec17,vec18, lw)
        pygame.draw.line(screen,color,vec18,vec19, lw)
        pygame.draw.line(screen,color,vec20,vec21, lw)
        pygame.draw.line(screen,color,vec21,vec22, lw)
        pygame.draw.line(screen,color,vec22,vec23, lw)
        pygame.draw.line(screen,color,vec23,vec24, lw)
        pygame.draw.line(screen,color,vec24,vec25,lw)
        pygame.draw.line(screen,color,vec26,vec1,lw)
        pygame.draw.line(screen,color,vec27,vec28,lw)
        pygame.draw.line(screen,color,vec28,vec29,lw)
        pygame.draw.line(screen,color,vec29,vec30,lw)
        pygame.draw.line(screen,color,vec26,vec31, lw)
        pygame.draw.line(screen,color,vec26,vec27,lw)
        pygame.draw.line(screen,color,vec27,vec2,lw)
        one(screen,color,c_one[0],c_one[1],lw,mag)
        two(screen,color,c_two[0],c_two[1],lw,mag)
        four(screen,color,c_four[0],c_four[1],lw,mag)
        five(screen,color,c_five[0],c_five[1],lw,mag)
        three(screen,color,c_three[0],c_three[1],lw,mag)
        pygame.display.update()
        fpsClock.tick(fps)

        '''to avoid lag while quiting'''
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                return(False)