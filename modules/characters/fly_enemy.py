from .character import Character
from ..map import map
from ..settings import screen
import pygame
from .hero import main_hero

class FlyEnemy(Character):
    def __init__(self, x, y, width, height, start_x, finish_x, speed):
        Character.__init__(self, x, y, width, height, "enemy1/fly/0.png", speed)
        self.finish_x = finish_x
        self.start_x = start_x

        self.attack_counter = 0
        self.is_explosion = False
        
        self.list_fly = self.create_animation_list("enemy1/fly", 2, False)
        self.list_fly_left = self.create_animation_list("enemy1/fly", 2, True)

        self.list_death = self.create_animation_list("enemy1/death", 5, False)
        self.list_death_left = self.create_animation_list("enemy1/death", 5, True)

        self.barrel = Character(0, 0, 100, 100, "barrel/0.png", 0)
        self.barrel.list_explosion = self.barrel.create_animation_list("barrel", 8)
    
    def attack(self):
        rect = pygame.Rect(self.x + self.width / 2 - 1, self.y + self.height * 0.75, 2, 700)
        # pygame.draw.rect(screen, "red", rect, 5)

        if main_hero.hero_rect.colliderect(rect) and self.attack_counter == 0:
            self.barrel.x = self.x + 45
            self.barrel.y = self.y + self.height * 0.75
            self.attack_counter = 150

        self.move_barrel()

    def move_barrel(self):
        if self.attack_counter > 0:
            self.attack_counter -= 1
            self.barrel.y += 4
            self.barrel.show_image()
            
            self.barrel_rect = pygame.Rect(self.barrel.x, self.barrel.y, self.barrel.width, self.barrel.height)
            
            if main_hero.hero_rect.colliderect(self.barrel_rect):
                if main_hero.is_protected: # Додав
                    main_hero.is_protected = False
                else:
                    main_hero.count_heart -= 1
                self.is_explosion = True
                self.attack_counter = -40
                self.barrel_rect.x = -1000
                
            elif not self.is_explosion:

                for block in map.COLLISION_LIST:
                    block_rect = pygame.Rect(block.x, block.y, block.width, block.height)

                    if block_rect.colliderect(self.barrel_rect):
                        self.attack_counter = -40
                        self.is_explosion = True
                        self.barrel_rect.x = -1000
                        break
        
        if self.attack_counter < 0:
            self.attack_counter += 1

        if self.is_explosion:
            self.barrel.show_image()
            self.barrel.play_animation(time=5, max_count=39, list_image=self.barrel.list_explosion)
            
            if self.barrel.image_counter == 38:
                self.is_explosion = False 
                self.barrel.x = -100
                self.barrel.y = -100
                self.barrel.image_counter = 0
            self.barrel.play_animation(time = 5, max_count = 39, list_image = self.barrel.list_explosion)

    def fly(self):
        self.attack()
        if self.direction == "right":
            self.x += self.speed
            if self.x >= self.finish_x:
                self.direction = "left"
        else:
            self.x -= self.speed
            if self.x <= self.start_x:
                self.direction = "right"
                
        self.play_animation(15, 29, self.list_fly, self.list_fly_left)
    
    def animation(self):
        if self.is_death:
            self.play_animation(10, 50, self.list_death, self.list_death)
            self.y += 4
            if self.y >= 700:
                map.enemy_list.remove(self)
        else:
            self.fly()

fly_enemy1 = FlyEnemy(300, 50, 140, 140, 300, 1000, 3)
map.enemy_list.append(fly_enemy1)