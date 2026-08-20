import pygame
from pyco import pyco
#function for fist motion

def fistmotion(screen,fps,fpsClock,velo_y,t):
    '''time_component...kinda'''
    for i in t:
            '''velo is velocity in pixels per second'''
            k=(i*velo_y)/fps
            #fill surface
            screen.fill((0,0,0))

        #all vectors for fist
            vec1 = pygame.Vector2(pyco(1.63,3.23-1.12,320,220+k,50))
            vec2 = pygame.Vector2(pyco(2.76,2.17-1.12,320,220+k,50))
            vec3 = pygame.Vector2(pyco(2.76,1.62-1.12,320,220+k,50))
        #
            vec4 = pygame.Vector2(pyco(0.56,2.219-1.12,320,220+k,50))
            vec5 = pygame.Vector2(pyco(1.78,2.651-1.12,320,220+k,50))
            vec6 = pygame.Vector2(pyco(2.43,2.021-1.12,320,220+k,50))
            vec7 = pygame.Vector2(pyco(2.435,1.22-1.12,320,220+k,50))
            vec8 = pygame.Vector2(pyco(0.15,0.409-1.12,320,220+k,50))
        #
            vec9= pygame.Vector2(pyco(2.25,1.15-1.12,320,220+k,50))
            vec10=pygame.Vector2(pyco(2.25,0.465-1.12,320,220+k,50))
            vec11=pygame.Vector2(pyco(0.127,-0.285-1.12,320,220+k,50))
        #
            vec12=pygame.Vector2(pyco(2.036,0.389-1.12,320,220+k,50))
            vec13=pygame.Vector2(pyco(2.036,-0.172-1.12,320,220+k,50))
            vec14=pygame.Vector2(pyco(0.145,-0.84-1.12,320,220+k,50))
        #
            vec15=pygame.Vector2(pyco(1.819,-0.249-1.12,320,220+k,50))
            vec16=pygame.Vector2(pyco(1.819,-0.67-1.12,320,220+k,50))
            vec17=pygame.Vector2(pyco(-0.27,-1.409-1.12,320,220+k,50))
            vec18=pygame.Vector2(pyco(-2.187,0.446-1.12,320,220+k,50))
            vec19=pygame.Vector2(pyco(-2.187,1.32-1.12,320,220+k,50))
        #
            vec20=pygame.Vector2(pyco(-2.187,0.94-1.12,320,220+k,50))
            vec21=pygame.Vector2(pyco(-3.214,2-1.12,320,220+k,50))
            vec22=pygame.Vector2(pyco(-3.217,2.823-1.12,320,220+k,50))
            vec23=pygame.Vector2(pyco(-1.96,4.08-1.12,320,220+k,50))
            vec24=pygame.Vector2(pyco(-1.074,4.08-1.12,320,220+k,50))
            vec25=pygame.Vector2(pyco(-0.26,3.232-1.12,320,220+k,50))
            vec26=pygame.Vector2(pyco(-0.71,2.11,320,220+k,50))
        #
            vec27=pygame.Vector2(pyco(0.135,1.53,320,220+k,50))
            vec28=pygame.Vector2(pyco(0.135,0.76,320,220+k,50))
            vec29=pygame.Vector2(pyco(0.62,0.284,320,220+k,50))
            vec30=pygame.Vector2(pyco(1.7,0.665,320,220+k,50))
        #
            vec_arc1=pygame.Vector2(pyco(2.435,0.3336,320,220+k,50))
            '''width of line'''
            lw = 2
            #connencting the position vectors
            #circle is just for reference while making(to be removed later)
            pygame.draw.circle(screen,pygame.Color(255,255,255),(1280/2,720/2),1)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec1, vec2, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec2, vec3, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec4,vec5, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec5,vec6, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec6,vec7, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec7,vec8, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec9,vec10,lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec10,vec11, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec12,vec13, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254), vec13,vec14, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec15,vec16, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec16,vec17, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec17,vec18, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec18,vec19, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec20,vec21, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec21,vec22, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec22,vec23, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec23,vec24, lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec24,vec25,lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec26,vec1,lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec27,vec28,lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec28,vec29,lw)
            pygame.draw.line(screen,pygame.Color(114,211,254),vec29,vec30,lw)

            #arc around thumb
            #arc cancel, will take too long to convert circle from original design into rectangular ellipse
            pygame.draw.line(screen,pygame.Color(114,211,254),vec3,vec_arc1, lw)
            
            pygame.display.update()

            fpsClock.tick(fps)
            
            '''to avoid lag while quiting'''
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    return(False)

#end of fistmotion()