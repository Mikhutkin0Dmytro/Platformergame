from .image import Sprite
import pygame
from .characters import main_hero

class Item(Sprite):
    def check_collect(self):
        item_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        if main_hero.hero_rect.colliderect(item_rect):

            if "battery" in self.name and main_hero.count_battery < 5:
                main_hero.count_battery +=1
                main_hero.battery.image = main_hero.battery.list_animation[main_hero.count_battery]
            elif "heart" in self.name and main_hero.count_heart < 3:
                main_hero.count_heart +=1
            elif "key" in self.name: # Додав
                main_hero.has_key = True
            elif "protect" in self.name:
                main_hero.is_protected = True # Додав

            item_list.remove(self)

item_list = [
    Item(425, 625, 25, 25, "heart.png"),
    Item(375, 275, 25, 25, "heart.png"),
    Item(625, 425, 25, 25, "items/protect.png"), 
    Item(350, 500, 50, 50, "items/battery1.png"), 
    Item(450, 500, 50, 50, "items/battery2.png"),
    Item(325, 275, 25, 25, "items/key.png"), 
]