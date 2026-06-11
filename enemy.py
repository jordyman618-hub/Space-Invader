import pygame


class Enemy():
    def __init__(self, enemy_hp,is_alive, x, y, enemy_defense,enemy_speed, width, height):
        self.enemy_hp = enemy_hp
        self.is_alive = is_alive
        self.x = x
        self.y = y
        self.enemy_defense = enemy_defense
        self.enemy_speed = enemy_speed
        self.width = width
        self.height = height

    def draw(self, screen):
        pygame.draw.rect(screen, (255,0,0), (self.x, self.y, self.width, self.height), width=0)

     #bouger le joueur
    def enemy_move(self,screen_width):
            self.x += self.enemy_speed
            if (self.x + self.width) > screen_width:
               self.enemy_speed = self.enemy_speed*-1
               self.x += self.enemy_speed
            if self.x < 0:
               self.enemy_speed = self.enemy_speed*-1
               self.x += self.enemy_speed
