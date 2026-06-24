import pygame
import os
import pytmx
from .settings import screen

class Map:
    def __init__(self, name):
        self.name = name
        self.enemy_list = []
        
        path = os.path.join(__file__, "..", "..", "tilemaps", self.name )
        path = os.path.abspath(path)
        
        self.TILEMAP = pytmx.load_pygame(path)
        
        self.WIDTH = self.TILEMAP.tilewidth
        self.HIGHT = self.TILEMAP.tileheight

        self.create_colision()
    
    def show(self):
        for layer in self.TILEMAP.visible_layers:
            if layer.name != "Collision" and layer.name != "LadderCollision":
                for x, y, tile in layer:
                    if tile != 0:
                        image = self.TILEMAP.get_tile_image_by_gid(tile)
                        screen.blit(image, (x * self.WIDTH, y * self.HIGHT))
    
    def create_colision(self):
        self.COLLISION_LIST = []
        layer = self.TILEMAP.get_layer_by_name("Collision")
        for object in layer:
            rect = pygame.Rect(object.x, object.y, object.width, object.height)
            self.COLLISION_LIST.append(rect)
        
        self.ladder_list = []
        for ladder in self.TILEMAP.get_layer_by_name("LadderCollision"):
            self.ladder_list.append(pygame.Rect(ladder.x, ladder.y, ladder.width, ladder.height)) 
            
map = Map("lvl1.tmx")