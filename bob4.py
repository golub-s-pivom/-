
import pygame

pygame.init()

# Камера и мир
room_w, room_h = 2000, 2000
window = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
win_width, win_height = window.get_size()
background = pygame.transform.scale(pygame.image.load('Комната1.png'), (room_w, room_h))
clock = pygame.time.Clock()
camera = pygame.Vector2(0, 0)


class GameSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_image, sprite_x, sprite_y, sprite_speed, w, h):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(sprite_image), (w, h))
        self.speed = sprite_speed
        self.rect = self.image.get_rect()
        self.rect.x = sprite_x
        self.rect.y = sprite_y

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
#class hit(GameSprite):
    #def zone(player):
        #keys = pygame.key.get_pressed()
        #if keys[pygame.K_LEFT]:

        
wall1 = Wall('Стена.png', 130,155,0,1690,5) 
wall2 = Wall('Стена.png', 130,155,0,5,400)
wall3 = Wall('Стена.png',130,547,0,791,5)
wall4 = Wall('Стена.png',920,545,0,5,1220)
wall5 = Wall('Стена.png',920,1750,0,895,5)
wall6 = Wall('Стена.png',1817,170,0,5,1590)
enemy = Enemy('враг.png', 700, 400, 10, 130,130)
player = Player('Bob.png', 1300, 1500, 10, 130, 130)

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
    wall1.reset(camera)
    wall2.reset(camera)
    wall3.reset(camera)
    wall4.reset(camera)
    wall5.reset(camera)
    wall6.reset(camera)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
