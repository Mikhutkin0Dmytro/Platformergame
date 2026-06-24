import pygame
from .settings import screen, font
from .map import map
from .characters import main_hero
from .image import background
from .items import item_list

fps = pygame.time.Clock() # - об'єкт, який керує кількістю кадрів в секунду

def start_programm():
    run = True
    win_rect = pygame.Rect(1450, 600, 50, 50)
    
    win_text = font.render("Ви перемогли ", True, "white")
    lose_text = font.render("Ви програли ", True, "white")
    win = False
    
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_f: # перевірка на натискання клавіши 'f'
                    main_hero.is_hold_blaster = not main_hero.is_hold_blaster
        if main_hero.count_heart > 0 and win == False:
            background.show_image()
            # for rect in map.COLLISION_LIST:
                # pygame.draw.rect(screen, "green", rect)
            map.show()
            main_hero.move()
            main_hero.show_image()
            main_hero.show_stats()
            # pygame.draw.rect(screen, "yellow", win_rect)

            for enemy in map.enemy_list:
                enemy.animation()
                enemy.show_image()  
            
            for item in item_list:
                item.show_image()
                item.check_collect()

            if main_hero.hero_rect.colliderect(win_rect) and main_hero.has_key:
                win = True
        elif win:
            screen.fill("Black")
            screen.blit(win_text, (520,330))
        elif main_hero.count_heart <= 0:
            screen.fill("Black")
            screen.blit(lose_text, (520,330))
            
        fps.tick(60) # - встановлює кількість кадрів
        pygame.display.flip()
        
        