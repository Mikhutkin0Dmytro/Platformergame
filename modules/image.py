import pygame, os
from .settings import screen
# from . import ... - показує поточну папку(директорію)

class Sprite:
    def __init__(self, x, y, width, height, name):
        self.x = x
        self.y = y
        self.width = width 
        self.height = height
        self.name = name
        self.image = self.load_image(name)

    def load_image(self, image_name, flip = False):
        path = os.path.join(__file__, "..", "..", "images", image_name)
        path = os.path.abspath(path)
        image = pygame.image.load(path)
        image = pygame.transform.scale(image, (self.width, self.height))
        if flip:
            image = pygame.transform.flip(image, True, False)
        return image
    
    def show_image(self):
        screen.blit(self.image,(self.x, self.y))
    
    def create_animation_list(self, folder_name, count_image, flip = False):
        list_image = []
        for count in range(count_image):
            image = self.load_image(f"{folder_name}/{count}.png", flip)
            list_image.append(image)
        return list_image

image1 = Sprite(x = 300, y = 300, width = 200, height = 200, name = "hero.png")
background = Sprite(x = 0, y = 0, width = 1500, height = 700, name = "bg.png")
