'''despite being the shortest function, I had call this one the heart of the program'''
#function to convert to pygame coordinate system
#the number multiplied by x acts as the magnification factor
def pyco(x,y,alpha,beta,mag):
    x1=(x*mag)+alpha
    y1=-(y*mag)+beta
    return((x1,y1))