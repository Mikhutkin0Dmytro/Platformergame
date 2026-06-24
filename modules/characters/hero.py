from ..image import Sprite
from .character import Character
from ..settings import screen
from ..map import map
import pygame

class Hero(Character):
    def __init__(self, x, y, width, height, name, speed):
        Character.__init__(self, x, y, width, height, name, speed)

        self.has_key = False

        self.is_protected = False
        self.protect_image = Sprite(25, 80, 40, 40, "items/protect.png")
        
        self.on_ladder = False
        self.list_climb = self.create_animation_list("hero/climb", 2)

        self.count_heart = 3
        self.shoot_counter = 0
        self.bullet = Sprite(0, 0, 20, 20, "hero/bullet.png")

        self.count_battery = 5
        self.battery = Sprite(10, 30, 40, 40, "battery/5.png")
        self.battery.list_animation = self.battery.create_animation_list("battery", 6)

        self.image_heart = Sprite(0, 25, 50, 50, "heart.png")
        self.empty_image_heart = Sprite(0, 25, 50, 50, "empty_heart.png")

        self.list_run = self.create_animation_list("hero/run", 6)
        self.list_run_left = self.create_animation_list("hero/run", 6, True)

        self.list_jump = self.create_animation_list("hero/jump", 2)
        self.list_jump_left = self.create_animation_list("hero/jump", 2, True)

        self.list_breath = self.create_animation_list("hero/breath", 11)

        self.list_crawl = self.create_animation_list("hero/crawl", 5)
        self.list_crawl_left = self.create_animation_list("hero/crawl", 5, True)

        self.is_hold_blaster = False
        self.list_shooting_run = self.create_animation_list("hero/shooting_run", 6)
        self.list_shooting_run_left = self.create_animation_list("hero/shooting_run", 6, True)
    
    def climb(self):
        touching_ladder = False
        active_ladder = None
        
        for ladder in map.ladder_list:
            extended_ladder = pygame.Rect(ladder.x, ladder.y - 15, ladder.width, ladder.height + 15) # Додав
            
            if self.hero_rect.colliderect(extended_ladder):
                touching_ladder = True
                active_ladder = ladder
                break
                
        if not touching_ladder:
            self.on_ladder = False
        else:
            pressing_up_down = self.list_key[pygame.K_w] or self.list_key[pygame.K_s]
            pressing_sides = self.list_key[pygame.K_a] or self.list_key[pygame.K_d]
            
            if pressing_up_down and not self.on_ladder and not pressing_sides:
                self.on_ladder = True
                ladder_center_x = active_ladder.x + (active_ladder.width / 2)
                self.x = ladder_center_x - (self.width / 2)
        
        if self.on_ladder:
            if self.list_key[pygame.K_w] and (self.y + self.height) > active_ladder.y: # Додав
                self.y -= 2
                self.play_animation(10, 20, self.list_climb)
            
            elif self.list_key[pygame.K_s]:
                self.y += 2
                self.play_animation(10, 20, self.list_climb)
            
            else:
                self.image = self.list_climb[0]

    def attack(self):
        if self.list_key[pygame.K_e] and self.is_hold_blaster and self.shoot_counter == 0 and self.count_battery > 0:
            self.shoot_counter = 200

            self.count_battery -= 1
            self.battery.image = self.battery.list_animation[self.count_battery]

            self.bullet.x = self.x + self.width / 2
            self.bullet.y = self.y + self.height / 2

            self.bullet.direction = self.direction
            if self.bullet.direction == "right":
                self.bullet.image = self.bullet.load_image("hero/bullet.png")
                self.image = self.list_shooting_run[0]
            else:
                self.bullet.image = self.bullet.load_image("hero/bullet.png", True)
                self.image = self.list_shooting_run_left[0]
                
        if self.shoot_counter > 0:
            self.move_bullet()
        
        elif self.shoot_counter < 0:
            self.shoot_counter += 1
        
    
    def move_bullet(self):
        if self.bullet.direction == "right":
            self.bullet.x += 8
        else:
            self.bullet.x -= 8

        self.bullet.show_image()
        self.shoot_counter -= 1

        bullet_rect = pygame.Rect(self.bullet.x, self.bullet.y, self.bullet.width, self.bullet.height)
        for block in map.COLLISION_LIST:
            block_rect = pygame.Rect(block.x, block.y, block.width, block.height)
            if bullet_rect.colliderect(block_rect):
                self.shoot_counter = -1
                break
        
        for enemy in map.enemy_list:
            enemy_rect = pygame.Rect(enemy.x, enemy.y, enemy.width, enemy.height)
            if enemy_rect.colliderect(bullet_rect):
                enemy.is_death = True
                enemy.image_counter = 0
                self.shoot_counter = -1
    
    def show_stats(self):
        for count in range(self.count_heart):
            if count < self.count_heart:
                screen.blit(self.image_heart.image, (50 * (count + 1), 25))
            else:
                screen.blit(self.empty_image_heart.image, (50 * (count + 1), 25))
                
        if self.is_protected:
            self.protect_image.show_image()
            
        self.battery.show_image()
    
    def jump(self):
        if self.list_key[pygame.K_SPACE] and self.can_fall == False and self.can_stand_up:
            self.jump_counter = 23

        if self.jump_counter > 0:
            self.y -= 11
            self.jump_counter -= 1
            if self.direction == "right":
                self.image = self.list_jump[0]
            else:
                self.image = self.list_jump_left[0]

    def move(self):
        self.list_key = pygame.key.get_pressed()
        self.chek_collision()
        self.jump()
        self.attack()
        self.climb()
        
        is_moving = False 

        if self.list_key[pygame.K_LSHIFT]:
            self.is_crawl = True
        elif self.can_stand_up:
            self.is_crawl = False
        
        if self.list_key[pygame.K_d] and self.can_move_right:
            self.x += self.speed
            self.direction = "right"
            is_moving = True
            self.on_ladder = False
        elif self.list_key[pygame.K_a] and self.can_move_left: 
            self.x -= self.speed
            self.direction = "left"
            is_moving = True
            self.on_ladder = False

        
        if self.jump_counter == 0 and self.can_fall == False:
            if is_moving:
                if self.is_hold_blaster:
                    self.play_animation(5, 29, self.list_shooting_run, self.list_shooting_run_left)
                else:
                    self.play_animation(5, 29, self.list_run, self.list_run_left)

                if self.is_crawl:
                    self.play_animation(15, 76, self.list_crawl, self.list_crawl_left)
            else:
                if self.list_key[pygame.K_e] and self.is_hold_blaster:
                    if self.direction == "right":
                        self.image = self.list_shooting_run[0]
                    else:
                        self.image = self.list_shooting_run_left[0]
                else:
                    self.play_animation(15, 164, self.list_breath)

                if self.is_crawl:
                    if self.direction == "right":
                        self.image = self.list_crawl[0]
                    else:
                        self.image = self.list_crawl_left[0]
                    
        if self.can_fall and self.on_ladder == False:
            self.y += 5
            if self.direction == "right":
                self.image = self.list_jump[1]
            else:
                self.image = self.list_jump_left[1]
        
main_hero = Hero(20, 570, 80, 80, "main_hero.png", 3)
