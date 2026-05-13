#Colourful Cars
#Imports
import pygame
import time
pygame.init()

#screen, display, and icon
screen = pygame.display.set_mode((1000,720), pygame.RESIZABLE)
game_icon = pygame.image.load('race_car.png')
pygame.display.set_icon(game_icon)
pygame.display.set_caption('Colourful Cars')

#colours here

#clock
clock = pygame.time.Clock()

#font (want to change in future)
font = pygame.font.Font("freesansbold.ttf", 50)

#message


#temp
time.sleep(3)

pygame.quit()
quit()