import pygame


class Enemy():
    def __init__(self, enemy_hp, x, y, enemy_defense, width, height):
        self.enemy_hp = enemy_hp
        self.x = x
        self.y = y
        self.enemy_defense = enemy_defense
        self.width = width
        self.height = height

    def draw(self, screen):
        pygame.draw.rect(screen, (255,0,0), (self.x, self.y, self.width, self.height), width=0)