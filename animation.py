import pygame
pygame.init()
from sys import exit
screen=pygame.display.set_mode((800,400))
pygame.display.set_caption("sky&ground")
clock=pygame.time.Clock()
text_font=pygame.font.Font(None,50)

sky_surface=pygame.image.load('graphic/Sky.png').convert()
ground_surface=pygame.image.load("graphic/ground.png").convert()
text_surface=text_font.render("my game",False,"black").convert_alpha()
snail_surface=pygame.image.load("graphic/snail1 (1).png")
snail_x_pos=500
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    screen.blit(sky_surface,(0,0))
    screen.blit(ground_surface,(0,300))
    screen.blit(text_surface,(300,50))
    snail_x_pos-=3
    if snail_x_pos<-100:snail_x_pos=800
    screen.blit(snail_surface,(snail_x_pos,250))
    pygame.display.update()
    clock.tick(60)