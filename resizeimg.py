#function for resizing image
import pygame
def resizeimg(img,mag):
    w,h=pygame.Surface.get_size(img)
    w*=mag
    h*=mag
    return(pygame.transform.scale(img,(w,h)))