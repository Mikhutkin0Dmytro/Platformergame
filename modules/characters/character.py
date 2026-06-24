import pygame
from ..image import Sprite
from ..settings import screen
from ..map import map

class Character(Sprite):
    def __init__(self, x, y, width, height, name, speed, direction = "right"):
        Sprite.__init__(self,x, y, width, height, name)
        self.speed = speed
        self.jump_counter = 0

        self.image_counter = 0
        self.direction = direction

        self.is_crawl = False
        self.is_death = False
        
    def chek_collision(self):
        self.hero_rect = pygame.Rect(self.x + 15, self.y + 5, self.width - 30, self.height - 8)
        
        if self.is_crawl:
            self.hero_rect = pygame.Rect(self.x + 15, self.y + 25, self.width - 30, self.height - 25)

        self.can_fall = True
        self.can_move_left = True
        self.can_move_right = True
        self.can_stand_up = True 

        for platform in map.COLLISION_LIST:
            rect_top = pygame.Rect(platform.x + 2, platform.y - 1, platform.width - 4, 1)
            rect_left = pygame.Rect(platform.x - 1, platform.y + 2, 1, platform.height - 4)
            rect_right = pygame.Rect(platform.x + platform.width, platform.y + 2, 1, platform.height - 4)
            rect_bottom = pygame.Rect(platform.x + 2, platform.y + platform.height, platform.width - 4, 1)

            if self.hero_rect.colliderect(rect_top):
                self.can_fall = False
                self.y = platform.y - self.height + 3

            if self.hero_rect.colliderect(rect_left): 
                self.can_move_right = False
                self.x = platform.x - self.width + 15

            if self.hero_rect.colliderect(rect_right): 
                self.can_move_left = False 
                self.x = platform.x + platform.width - 15

            if self.hero_rect.colliderect(rect_bottom):
                self.jump_counter = 0
                self.can_stand_up = False
                
                if self.is_crawl:
                    self.y = platform.y + platform.height - 25
                else:
                    self.y = platform.y + platform.height - 5
    
    def play_animation(self, time, max_count, list_image, list_image_left = None):
        self.image_counter += 1
        if self.image_counter >= max_count:
            self.image_counter = 0
        
        if list_image_left and self.direction == "left":
            self.image = list_image_left[self.image_counter // time]
        else:
            self.image = list_image[self.image_counter // time]