import pygame
import sys
import random

pygame.init()
screen = pygame.display.set_mode((350, 600))
clock = pygame.time.Clock()

class Apple:
    def __init__(self, image, position, speed):
        self.image = image
        self.rect = self.image.get_rect(topleft = position)
        self.speed = speed

    def move(self):
        self.rect.y += self.speed

class Bomb:
    def __init__(self, image, position, speed):
        self.image = image
        self.rect = self.image.get_rect(topleft=position)
        self.speed = speed

    def move(self):
        self.rect.y += self.speed

#variables
speed = 3
score = 0
lives = 5

#constants
TILESIZE = 32

#floor
floor_image = pygame.image.load('assets/floor.png').convert_alpha()
floor_image = pygame.transform.scale(floor_image, (TILESIZE*15, TILESIZE*5))
floor_rect = floor_image.get_rect(bottomleft = (0, screen.get_height()))

#player
player_image = pygame.image.load('assets/player_static.png').convert_alpha()
player_image = pygame.transform.scale(player_image, (TILESIZE, TILESIZE*2))
player_rect = player_image.get_rect(center = (screen.get_width()/2,
                                              screen.get_height()-floor_image.get_height()-(player_image.get_height()/2)))
#apple
apple_image = pygame.image.load('assets/apple.png').convert_alpha()
apple_image = pygame.transform.scale(apple_image, (TILESIZE, TILESIZE))

apples = [
    Apple(apple_image, (100, 0), 3),
    Apple(apple_image, (300, 0), 3)
]

#bomb
bomb_image = pygame.image.load('assets/bomb.png').convert_alpha()
bomb_image = pygame.transform.scale(bomb_image, (48, 48))
bombs = [
    Bomb(bomb_image, (random.randint(50, 300), -200), 4)
]


#fonts
font = pygame.font.Font('assets/PixeloidMono.ttf', TILESIZE//2)

#sound fx
pickup = pygame.mixer.Sound('assets/powerup.mp3')
pickup.set_volume(0.1)

running = True

def update():
    global speed
    global score
    global lives

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_rect.x -= 8
    if keys[pygame.K_RIGHT]:
        player_rect.x += 8

    #apple movement
    for apple in apples:
        apple.move()
        if apple.rect.colliderect(floor_rect):
            lives -= 1
            apples.remove(apple)
            apples.append(Apple(apple_image, (random.randint(50, 300), -50), speed))
        elif apple.rect.colliderect(player_rect):
            apples.remove(apple)
            apples.append(Apple(apple_image, (random.randint(50, 300), -50), speed))
            speed += 0.1
            score += 1
            pickup.play()

    #bomb movement
    for bomb in bombs:
        bomb.move()
        if bomb.rect.colliderect(player_rect):
            lives = 0  # end game instantly
        elif bomb.rect.top > screen.get_height():
            bomb.rect.topleft = (random.randint(50, 300), -200)


def draw():
    screen.fill('lightblue')
    screen.blit(floor_image, floor_rect)
    screen.blit(player_image, (player_rect))

    for apple in apples:
        screen.blit(apple.image, apple.rect)

    for bomb in bombs:
        screen.blit(bomb.image, bomb.rect)

    score_text = font.render(f'Score: {score}', True, "white")
    screen.blit(score_text, (5,5))

    lives_text = font.render(f'Lives: {lives}', True, "white")
    screen.blit(lives_text, (5, 25))

def draw_game_over(score):
    screen.fill('lightblue')

    ghost_rect = player_image.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
    screen.blit(player_image, ghost_rect)

    WHITE = (255, 255, 255)
    game_over_text = font.render(f"Game Over! Your Score: {score}", True, WHITE)

    text_rect = game_over_text.get_rect(center=(ghost_rect.centerx, ghost_rect.top - 40))
    screen.blit(game_over_text, text_rect)

    pygame.display.update()



#game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if lives <= 0:
        draw_game_over(score)
    else:
        update()
        draw()

    clock.tick(60)
    pygame.display.update()
