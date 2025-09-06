import pygame
import sys
pygame.init()
screen=pygame.display.set_mode((600,400))
pygame.display.set_caption("shapes")

WHITE = (255,255,255)

AQUA= (0,255,222)
RED= (255,61,61)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(WHITE)
    pygame.draw.polygon(screen,AQUA,[(100,200),(300,200),(250,0)])
    pygame.draw.rect(screen,RED,(100,200,200,200))
    
    pygame.display.flip()