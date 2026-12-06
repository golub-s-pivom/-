
import pygame

#Камера и мир
room_w, room_h = 2000,2000
win_widht, win_height = 1000, 1450

window = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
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
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[pygame.K_d] and self.rect.x < win_widht - 65:
            self.rect.x += self.speed
        if keys[pygame.K_s] and self.rect.y > 5:
            self.rect.y += self.speed
        if keys[pygame.K_w] and self.rect.y < win_widht - 65:
            self.rect.y -= self.speed

player = Player('Bob.png',100,200,10,130,130)
#цикл
game = True
while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                game = False
    window.blit(background, (0,0))
    player.move()
    player.reset()
    pygame.display.update()
    clock.tick(60)