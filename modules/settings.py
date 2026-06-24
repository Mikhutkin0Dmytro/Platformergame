import pygame

pygame.init() # - ініціалізує(створює) додаткові налаштування для pygame(шрифт, звук)
font = pygame.font.Font(None, size=100)
screen = pygame.display.set_mode((1500, 700))
pygame.display.set_caption("Window")

