
import pygame 
import time 

#Камера и мир
room_w, room_h = 2000,2500
win_widht, win_height = 50, 60
window = pygame.display.set_mode((win_widht, win_height),  pygame.FULLSCREEN)
background = pygame.transform.scale(pygame.image.load('Комната1.png'),(room_w,room_h))
clock = pygame.time.Clock()

#класы 
class GameSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_image, sprite_x, sprite_y, sprite_speed,w,h):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(sprite_image),(w,h))
        self.speed = sprite_speed
        self.rect = self.image.get_rect()
        self.rect.x = sprite_x
        self.rect.y = sprite_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def move(self):
        keys = keys.get_pressed()
        if keys[pygame.K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[pygame.K_d] and self.rect.x < window_width - 65:
            self.rect.x += self.speed
        if keys[pygame.K_s] and self.rect.y > 5:
            self.rect.x -= self.speed
        if keys[pygame.K_w] and self.rect.y < window_width - 65:
            self.rect.x += self.speed

player = Player('Bob.png',1300,2000,10,130,130)
#цикл
game = True
while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False 
    window.blit(background, (0,0))
    player.update()
    player.reset()
    pygame.display.update()