import pygame
import random
import math

# Initialize pygame
pygame.init()




screen = pygame.display.set_mode((800, 500))

# Background 
background = pygame.image.load("BACKG.png")

# Title & Icon
pygame.display.set_caption("Space Invader")
icon = pygame.image.load("ufoo.png")
pygame.display.set_icon(icon)

# Player
playerImg = pygame.image.load("P.png")
playerX = 370
playerY = 480
playerX_change = 0

# Enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 10 # Part 2 - more enemies
for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load("E.png"))
    enemyX.append(random.randint(0, 735))
    enemyY.append(random.randint(50, 150))
    enemyX_change.append(5)     # Part 2 - faster
    enemyY_change.append(50)    # Part 2 - bigger drop

# Bullet
bulletImg = pygame.image.load("GUN.png")
bulletX = 0
bulletY = 480
bulletY_change = 10
bullet_state = "ready" # ready = cannot see, fire = moving 

# Score
score_value = 0
font = pygame.font.Font("freesansbold.ttf", 40)

textX = 10
textY = 10


over_font = pygame.font.Font("freesansbold.ttf", 80)

# Functions
def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))


def game_over_text():
    over = over_font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(over, (150, 250))


def player(x, y):
    screen.blit(playerImg, (x, y))


def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))


def fire_bullet(x, y):
    global bullet_state 
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))


def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((math.pow(enemyX - bulletX, 2)) + (math.pow(enemyY - bulletY, 2)))

    if distance < 27:
        return True
    return False


# Game Loop
running = True
while running:
    
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Keyboard control
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bulletX = playerX
                    fire_bullet(bulletX, bulletY)

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                playerX_change = 0


# Player movement 
    playerX += playerX_change
    if playerX <= 0:
        playerX = 0
    elif playerX >= 736:
        playerX = 736

# Enemy movement
    for i in range(num_of_enemies):
    
    
       if enemyY[i] > 440: # Game Over
        for j in range(num_of_enemies):
            enemyY[j] = 2000
        game_over_text()
        break

       enemyX[i] += enemyX_change[i]
    
       if enemyX[i] <= 0: 
           enemyX_change[i] = 5
           enemyY[i] += enemyY_change[i]

       elif enemyX[i] >= 736:
           enemyX_change[i] = -5
           enemyY[i] += enemyY_change[i]

    # Collision 
       collision = isCollision(enemyX[i], enemyY[i], bulletX, bulletY)
       if collision: 
           bulletY = 480
           bullet_state = "ready"
           score_value += 1
        
           enemyX[i] = random.randint(0, 735)
           enemyY[i] = random.randint(50, 150)

       enemy(enemyX[i], enemyY[i], i)

# Bullet Movement
    if bulletY <= 0:
        bulletY = 480
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    player(playerX, playerY)
    show_score(textX, textY)

    pygame.display.update()
        


    

