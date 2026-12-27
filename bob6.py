from pathlib import Path
import pygame

pygame.init()
ASSETS = Path(__file__).parent / "sprites"
# Камера и мир
room_w, room_h = 2000, 2000
window = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
win_width, win_height = 80,90
def asset(name):
    return str(ASSETS / name)
background = pygame.image.load(
    asset("Комната1.png")
).convert()
clock = pygame.time.Clock()
camera = pygame.Vector2(0, 0)


class GameSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_image, sprite_x, sprite_y, sprite_speed, w, h,hp):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(sprite_image), (w, h))
        self.speed = sprite_speed
        self.rect = self.image.get_rect()
        self.rect.x = sprite_x
        self.rect.y = sprite_y
        self.hp = 30

    def reset(self, offset):
        window.blit(self.image, (self.rect.x - offset.x, self.rect.y - offset.y))


class Player(GameSprite):
    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[pygame.K_d] and self.rect.x < room_w - self.rect.width:
            self.rect.x += self.speed
        if keys[pygame.K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[pygame.K_s] and self.rect.y < room_h - self.rect.height:
            self.rect.y += self.speed
class Enemy(GameSprite):
    def zagluchka(self):
        pass
class Wall(GameSprite):
        def nichego(self):
            pass   
class Bulett(GameSprite):
    def ne(self):
        pass
    
        
        
enemy = Enemy(asset('враг.png'), 700, 400, 10, 130,130,30)
player = Player(asset('Bob.png'), 1300, 1500, 10, 130, 130,30)

game = True
while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            game = False
            
    player.move()

    camera.x += (player.rect.centerx - win_width / 2 - camera.x) * 0.1
    camera.y += (player.rect.centery - win_height / 2 - camera.y) * 0.1
    camera.x = max(0, min(camera.x, room_w - win_width))
    camera.y = max(0, min(camera.y, room_h - win_height))
    window.blit(background, (-camera.x, -camera.y))
    player.reset(camera)
    enemy.reset(camera)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
