#reflection of point
import pygame
import matplotlib
def rflxn(t1,t2):
    if len (t1)!=2:
        return("error: invalid point")
    if len (t2)!=3:
        return("error: invalid coefficients of line")
    x=t1[0]
    y=t1[1]
    a=t2[0]
    b=t2[1]
    c=t2[2]
    k=(a**2+b**2)
    xr = (b**2-a**2)*x - 2*a*b*y - 2*a*c
    xr=xr/k
    yr = (a**2-b**2)*y-2*a*b*x-2*b*c
    yr=yr/k
    return(xr,yr)

#testing
