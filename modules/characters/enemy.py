from .character import Character
from ..map import map
from ..settings import screen
from .hero import main_hero
import pygame
from ..image import Sprite

class Enemy(Character):
    def __init__(self, x, y, width, height, speed, finish_x):
        Character.__init__(self, x, y, width, height, "enemy3/move/0.png", speed)

        self.finish_x = finish_x
        self.start_x = x
        
        self.shooter_count = 0
        self.bullet = Sprite(0, 0, 20, 20,"enemy3/bullet.png")
        self.bullet_rect = pygame.Rect(0, 0, 20, 20)

        self.list_move = self.create_animation_list('enemy3/move', 5)
        self.list_move_left = self.create_animation_list('enemy3/move', 5, True)

        self.list_death = self.create_animation_list('enemy3/death', 4)
        self.list_death_left = self.create_animation_list('enemy3/death', 4, True)
    
    def move(self):
        self.chek_collision()

        if self.direction == "right" and self.can_move_right:
            self.x += self.speed
        elif self.direction == "left" and self.can_move_left:
            self.x -= self.speed
            
        if self.x >= self.finish_x or self.can_move_right == False:
            self.direction = "left"
        if self.x <= self.start_x or self.can_move_left == False:
            self.direction = "right"
    
    def atack(self):
        if self.direction == "right":
            enemy_view_rect = pygame.Rect(self.x + 80, self.y, self.width * 3, self.height)
        else:
            enemy_view_rect = pygame.Rect(self.x - self.width * 3, self.y, self.width * 3, self.height)
        
        # pygame.draw.rect(screen, "yellow", enemy_view_rect)
        if main_hero.hero_rect.colliderect(enemy_view_rect) and self.shooter_count == 0:
            self.shooter_count = 200
            
            self.bullet.x = self.x + self.width / 2 - self.bullet.width / 2 
            self.bullet.y = self.y + self.height / 1.6 - self.bullet.height / 2 

            self.bullet.direction = self.direction

            if self.bullet.direction == "right":
                self.bullet.image = self.bullet.load_image("enemy3/bullet.png")
            else:
                self.bullet.image = self.bullet.load_image("enemy3/bullet.png", True) 
            
            self.bullet_rect = pygame.Rect(
                self.bullet.x,
                self.bullet.y,
                self.bullet.width,
                self.bullet.height
            )
            
        if self.shooter_count > 0:
            self.move_bullet()

            for block in map.COLLISION_LIST:
                block_rect = pygame.Rect(block.x, block.y, block.width, block.height)

                if block_rect.colliderect(self.bullet_rect):
                    self.shoot_counter = -50
                    self.bullet.x = -100
                    self.bullet.y = -100
                    break
        
        if self.shooter_count < 0:
            self.shooter_count += 1
    
    def move_bullet(self):
        if self.bullet.direction == "right":
            self.bullet.x += 8
        else:
            self.bullet.x -= 8
        
        self.bullet.show_image()

        self.shooter_count -= 1
        
        self.bullet_rect = pygame.Rect(
            self.bullet.x,
            self.bullet.y,
            self.bullet.width,
            self.bullet.height
        )
        
        if main_hero.hero_rect.colliderect(self.bullet_rect):
            if main_hero.is_protected: # Додав
                main_hero.is_protected = False
            else:
                main_hero.count_heart -= 1
            self.shooter_count = -50
            self.bullet.x = -100
            self.bullet.y = -100
                
    def animation(self):
        if self.is_death == True:
            self.play_animation(10, 40, self.list_death, self.list_death_left)
            if self.image_counter == 39:
                map.enemy_list.remove(self)
        else:
            self.move()
            self.atack()
            self.play_animation(7, 35, self.list_move, self.list_move_left)

enemy1 = Enemy(750, 570, 80, 80, 2, 1200)

map.enemy_list.append(enemy1)