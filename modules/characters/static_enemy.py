from .character import Character
import pygame
from ..settings import screen
from .hero import main_hero
from ..map import map

class StaticEnemy(Character):
    def __init__(self, x, y, width, height, direction):
        Character.__init__(self,x, y, width, height, "enemy2/atack/0.png", 0)
        
        self.list_atack = self.create_animation_list("enemy2/atack", 6)
        self.list_atack_left = self.create_animation_list("enemy2/atack", 6, True)

        self.list_death = self.create_animation_list("enemy2/death", 6)
        self.list_death_left = self.create_animation_list("enemy2/death", 6, True)
        
        self.direction = direction
        if self.direction == "right":
            self.image = self.list_atack[0]
        else:
            self.image = self.list_atack_left[0]
        
        self.enemy_rect = pygame.Rect(0,0,0,0)
    
    def atack(self):
        if self.direction == "right":
            self.enemy_rect = pygame.Rect(self.x + self.width / 2, self.y, self.width * 0.75, self.height)
        else:
            self.enemy_rect = pygame.Rect(self.x - self.width / 4, self.y, self.width * 0.75, self.height)

        # pygame.draw.rect(screen, "yellow", self.enemy_rect)
        
        if main_hero.hero_rect.colliderect(self.enemy_rect) and self.image_counter == 0:
            self.image_counter = 1
    
    def animation(self):
        if self.is_death:
            self.play_animation(10, 60, self.list_death, self.list_death_left)
            if self.image_counter == 59:
                map.enemy_list.remove(self)
        else:
            self.atack()
            if self.image_counter > 0:
                self.play_animation(10, 60, self.list_atack, self.list_atack_left)
                
            if self.image_counter == 59:
                if main_hero.hero_rect.colliderect(self.enemy_rect):
                    if main_hero.is_protected: # Додав
                        main_hero.is_protected = False
                    else:
                        main_hero.count_heart -= 1

static_enemy1 = StaticEnemy(730,370,80,80,'left')
map.enemy_list.append(static_enemy1)