import pygame
import random
pygame.init()

# LAYAR
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AWAS ADA MOBIL")
clock = pygame.time.Clock()

# Warna
GREEN = (34,177,76)
GRAY = (50,50,50)
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (200,0,0)
YELLOW = (255,200,0)
SKIN = (255,220,180)

# CLASS
class Character:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Player(Character):
    def __init__(self):
        super().__init__(WIDTH//2, HEIGHT - 100)
        self.vel = 0
        self.acc = 0.5
        self.friction = 0.15
        self.step = 0

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.vel -= self.acc
        if keys[pygame.K_RIGHT]:
            self.vel += self.acc

        self.vel *= (1 - self.friction)
        self.x += self.vel

        if self.x < 70:
            self.x = 70
            self.vel = 0
        if self.x > WIDTH - 70:
            self.x = WIDTH - 70
            self.vel = 0

        self.step += 0.2

    def draw(self):
        x = int(self.x)
        y = int(self.y)

        # kepala
        pygame.draw.circle(screen, SKIN, (x, y-35), 12)
        pygame.draw.circle(screen, BLACK, (x-4, y-38), 2)
        pygame.draw.circle(screen, BLACK, (x+4, y-38), 2)

        # rambut
        pygame.draw.arc(screen, BLACK, (x-12, y-47, 24, 20), 0, 3.14, 3)

        # badan
        pygame.draw.rect(screen, (0,100,255), (x-10, y-20, 20, 30))
        pygame.draw.line(screen, (0,70,200), (x, y-20), (x, y+10), 2)

        # tangan
        pygame.draw.line(screen, SKIN, (x-10, y-15), (x-20, y), 4)
        pygame.draw.line(screen, SKIN, (x+10, y-15), (x+20, y), 4)

        # kaki animasi
        offset = int(8 * abs(pygame.math.Vector2(1,0).rotate(self.step*60).y))
        pygame.draw.line(screen, BLACK, (x-5, y+10), (x-10, y+25+offset), 4)
        pygame.draw.line(screen, BLACK, (x+5, y+10), (x+10, y+25-offset), 4)

        # sepatu
        pygame.draw.rect(screen, BLACK, (x-12, y+25+offset, 8, 4))
        pygame.draw.rect(screen, BLACK, (x+6, y+25-offset, 8, 4))

class Car(Character):
    def __init__(self, speed):
        x_pos = random.choice([80, 150, 220, 290])
        super().__init__(x_pos, -80)
        self.w = 40
        self.h = 60
        self.speed = speed
        self.color = random.choice([RED, YELLOW, WHITE])

    def move(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.reset()

    def reset(self):
        self.y = -80
        self.x = random.choice([80, 150, 220, 290])

    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.w, self.h))
        pygame.draw.rect(screen, BLACK, (self.x+5, self.y+10, 30, 20))
        pygame.draw.circle(screen, BLACK, (self.x+8, self.y+55), 5)
        pygame.draw.circle(screen, BLACK, (self.x+32, self.y+55), 5)

# COLLISION
def collision(px, py, car):
    return (px > car.x and px < car.x + car.w and
            py > car.y and py < car.y + car.h)

# RESET GAME
def reset_game():
    return Player(), [Car(5), Car(6)], 0, 3

player, cars, score, lives = reset_game()
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 64)
game_over = False

# LOOP
running = True
while running:
    clock.tick(60)
    screen.fill(GREEN)
    pygame.draw.rect(screen, GRAY, (50, 0, WIDTH-100, HEIGHT))

    # garis jalan
    for i in range(0, HEIGHT, 40):
        pygame.draw.rect(screen, WHITE, (WIDTH//2 - 5, i, 10, 20))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_r:
                    player, cars, score, lives = reset_game()
                    game_over = False
                if event.key == pygame.K_ESCAPE:
                    running = False
    keys = pygame.key.get_pressed()

    if not game_over:
        player.move(keys)

        for car in cars:
            car.move()

        score += 1

        if score % 1000 == 0:
            cars.append(Car(random.randint(6, 10)))

        for car in cars:
            car.speed = 5 + score // 700

        for car in cars:
            if collision(player.x, player.y, car):
                lives -= 1
                car.reset()
                if lives <= 0:
                    game_over = True

    # gambar
    player.draw()
    for car in cars:
        car.draw()

    # UI
    screen.blit(font.render("Score: " + str(score), True, WHITE), (10, 10))
    screen.blit(font.render("Lives: " + str(lives), True, WHITE), (10, 40))

    # GAME OVER
    if game_over:
        screen.blit(big_font.render("GAME OVER", True, RED), (90, 250))
        screen.blit(font.render("R = Restart", True, WHITE), (130, 320))
        screen.blit(font.render("ESC = Keluar", True, WHITE), (120, 350))

    pygame.display.update()

pygame.quit()