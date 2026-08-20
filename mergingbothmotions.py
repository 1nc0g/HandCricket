import pygame
from rflxn import rflxn

from pyco import pyco


#for merging motion of fist and reflection
def combinedfistmotion(screen,fps,fpsClock,velo_y,t,mag):
    '''time_component...kinda'''
    for i in t:
        '''velo is velocity in pixels per second'''
        k=velo_y*(i/fps)
        #fill surface
        screen.fill((0,0,0))
        vec1 = pygame.Vector2(pyco(1.63,3.23-1.12,320,220+k,mag))
        vec2 = pygame.Vector2(pyco(2.76,2.17-1.12,320,220+k,mag))
        vec3 = pygame.Vector2(pyco(2.76,1.62-1.12,320,220+k,mag))
        #
        vec4 = pygame.Vector2(pyco(0.56,2.219-1.12,320,220+k,mag))
        vec5 = pygame.Vector2(pyco(1.78,2.651-1.12,320,220+k,mag))
        vec6 = pygame.Vector2(pyco(2.43,2.021-1.12,320,220+k,mag))
        vec7 = pygame.Vector2(pyco(2.435,1.22-1.12,320,220+k,mag))
        vec8 = pygame.Vector2(pyco(0.15,0.409-1.12,320,220+k,mag))
        #
        vec9= pygame.Vector2(pyco(2.25,1.15-1.12,320,220+k,mag))
        vec10=pygame.Vector2(pyco(2.25,0.465-1.12,320,220+k,mag))
        vec11=pygame.Vector2(pyco(0.127,-0.285-1.12,320,220+k,mag))
        #
        vec12=pygame.Vector2(pyco(2.036,0.389-1.12,320,220+k,mag))
        vec13=pygame.Vector2(pyco(2.036,-0.172-1.12,320,220+k,mag))
        vec14=pygame.Vector2(pyco(0.145,-0.84-1.12,320,220+k,mag))
        #
        vec15=pygame.Vector2(pyco(1.819,-0.249-1.12,320,220+k,mag))
        vec16=pygame.Vector2(pyco(1.819,-0.67-1.12,320,220+k,mag))
        vec17=pygame.Vector2(pyco(-0.27,-1.409-1.12,320,220+k,mag))
        vec18=pygame.Vector2(pyco(-2.187,0.446-1.12,320,220+k,mag))
        vec19=pygame.Vector2(pyco(-2.187,1.32-1.12,320,220+k,mag))
        #
        vec20=pygame.Vector2(pyco(-2.187,0.94-1.12,320,220+k,mag))
        vec21=pygame.Vector2(pyco(-3.214,2-1.12,320,220+k,mag))
        vec22=pygame.Vector2(pyco(-3.217,2.823-1.12,320,220+k,mag))
        vec23=pygame.Vector2(pyco(-1.96,4.08-1.12,320,220+k,mag))
        vec24=pygame.Vector2(pyco(-1.074,4.08-1.12,320,220+k,mag))
        vec25=pygame.Vector2(pyco(-0.26,3.232-1.12,320,220+k,mag))
        vec26=pygame.Vector2(pyco(-0.71,2.11,320,220+k,mag))
        #
        vec27=pygame.Vector2(pyco(0.135,1.53,320,220+k,mag))
        vec28=pygame.Vector2(pyco(0.135,0.76,320,220+k,mag))
        vec29=pygame.Vector2(pyco(0.62,0.284,320,220+k,mag))
        vec30=pygame.Vector2(pyco(1.7,0.665,320,220+k,mag))
        #
        vec_arc1=pygame.Vector2(pyco(2.435,0.3336,320,220+k,mag))
        #reflected vectors
        #t2 contains values of a, b and c for mirror given by ax+by+c=0 respectively
        t2=(-1,0,640)

        vec1r= pygame.Vector2(rflxn(vec1,t2))
        vec2r= pygame.Vector2(rflxn(vec2,t2))
        vec3r= pygame.Vector2(rflxn(vec3,t2))
        vec4r= pygame.Vector2(rflxn(vec4,t2))
        vec5r= pygame.Vector2(rflxn(vec5,t2))
        vec6r= pygame.Vector2(rflxn(vec6,t2))
        vec7r= pygame.Vector2(rflxn(vec7,t2))
        vec8r= pygame.Vector2(rflxn(vec8,t2))
        vec9r= pygame.Vector2(rflxn(vec9,t2))
        vec10r= pygame.Vector2(rflxn(vec10,t2))
        vec11r= pygame.Vector2(rflxn(vec11,t2))
        vec12r= pygame.Vector2(rflxn(vec12,t2))
        vec13r= pygame.Vector2(rflxn(vec13,t2))
        vec14r= pygame.Vector2(rflxn(vec14,t2))
        vec15r= pygame.Vector2(rflxn(vec15,t2))
        vec16r= pygame.Vector2(rflxn(vec16,t2))
        vec17r= pygame.Vector2(rflxn(vec17,t2))
        vec18r= pygame.Vector2(rflxn(vec18,t2))
        vec19r= pygame.Vector2(rflxn(vec19,t2))
        vec20r= pygame.Vector2(rflxn(vec20,t2))
        vec21r= pygame.Vector2(rflxn(vec21,t2))
        vec22r= pygame.Vector2(rflxn(vec22,t2))
        vec23r= pygame.Vector2(rflxn(vec23,t2))
        vec24r= pygame.Vector2(rflxn(vec24,t2))
        vec25r= pygame.Vector2(rflxn(vec25,t2))
        vec26r= pygame.Vector2(rflxn(vec26,t2))
        vec27r= pygame.Vector2(rflxn(vec27,t2))
        vec28r= pygame.Vector2(rflxn(vec28,t2))
        vec29r= pygame.Vector2(rflxn(vec29,t2))
        vec30r= pygame.Vector2(rflxn(vec30,t2))
        vec_arc1=pygame.Vector2(pyco(2.435,0.3336,320,220+k,mag))
        vec_arc1r=pygame.Vector2(rflxn(vec_arc1,t2))
        '''width of line'''
        lw = 2
        #connencting the position vectors
        #circle is just for reference while making(to be removed later)
        #<circle removed>
        pygame.draw.line(screen,pygame.Color(114,211,254), vec1r, vec2r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec2r, vec3r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec4r,vec5r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec5r,vec6r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec6r,vec7r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec7r,vec8r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec9r,vec10r,lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec10r,vec11r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec12r,vec13r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254), vec13r,vec14r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec15r,vec16r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec16r,vec17r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec17r,vec18r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec18r,vec19r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec20r,vec21r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec21r,vec22r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec22r,vec23r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec23r,vec24r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec24r,vec25r,lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec26r,vec1r,lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec27r,vec28r,lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec28r,vec29r,lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec29r,vec30r,lw)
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
        pygame.draw.line(screen,pygame.Color(114,211,254),vec3r,vec_arc1r, lw)
        pygame.draw.line(screen,pygame.Color(114,211,254),vec3,vec_arc1, lw)
        
        pygame.display.update()

        fpsClock.tick(fps)
        
        '''to avoid lag while quiting'''
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                return(False)