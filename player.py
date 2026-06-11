import pygame


class Player():
    def __init__(self, hp, is_alive, defense, x, y, width, height):
        self.hp =hp
        self.is_alive = is_alive
       # self.attack = attack
        self.defense = defense
        self.x =x
        self.y =y
        self.width =width
        self.height =height

    def draw(self, screen):
        pygame.draw.rect(screen, (0,0,238), (self.x, self.y, self.width, self.height), width=0)

    #bouger le joueur
    def player_move(self, event, player_speed):
      if event.type == pygame.KEYDOWN:
        if event.key ==pygame.K_RIGHT:
            self.x += player_speed
        
        if event.key ==pygame.K_LEFT:
            self.x -= player_speed

    #collision avec le mur
    def wall_collision(self, screen_width):
        if (self.x + self.width) > screen_width:
            self.x = screen_width - self.width
        if self.x < 0:
            self.x = 0