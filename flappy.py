import pygame
import random

# Initialiseer Pygame
pygame.init()
# Stel de schermgrootte in
screen_width = 800
screen_height = 750

# Maak het scherm
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird")
pygame.display.set_caption("Cijfers tekenen")

# Kleuren
white = (255, 255, 255)
yellow = (255, 255, 0)
green = (0, 255, 0)
black = (0, 0, 0)

font = pygame.font.Font(None, 36)



bird_width = 50
bird_height = 50
bird_x = 175
bird_y = 300
bird_y_change = 0
gravity = 0.001
jump_strength = -0.5  


pipe_width = 50
pipe_height = random.randint(300, 500)
pipe_x = 800
pipe_y = 0
pipe_speed = 0.3



bird_score = 0
score_increased = False

def display_pipe(x, y):
    pygame.draw.rect(screen, green, (x, y, pipe_width, pipe_height))


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
   
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_y_change = jump_strength 

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Linkermuisknop
                bird_y_change = jump_strength

    if bird_x > pipe_x + pipe_width and not score_increased:
        bird_score += 1
        score_increased = True 
    
    if bird_x < pipe_x + pipe_width:
        score_increased = False

    pygame.display.update()
    
    bird_y_change += gravity
    bird_y += bird_y_change
    
   
    bird_collision = True
    if bird_y < 0:
        bird_y = 0
    if bird_y > 700: 
        bird_y = 700
   

    pipe_x -= pipe_speed
    if pipe_x < -50:
        pipe_x = 800
        pipe_height = random.randint(50, 350)
        pipe_y = random.randint(-300, 0)  
        pipe_height = 500 
        
    if bird_x < pipe_x + pipe_width and bird_x + bird_width > pipe_x:
        if bird_y < pipe_y + pipe_height or bird_y + bird_height > pipe_y + 700:
            bird_collision = True
            print("Collision")
            break
    
    if bird_y == 700:
        bird_collision = True
        print("Collision")
        break
    if bird_y == 0:
        bird_collision = True
        print("Collision")
        break    
    

    
    
    
    
    screen.fill(white)
    pygame.draw.rect(screen, yellow, (bird_x, bird_y, bird_width, bird_height))
    pygame.draw.rect(screen, green, (pipe_x, pipe_y, pipe_width, pipe_height))
    pygame.draw.rect(screen, green, (pipe_x, pipe_y +700, pipe_width, pipe_height))
    
    score_text = font.render(str(bird_score), True, black)
    screen.blit(score_text, (760, 20))  
    
    
    

    # pygame.display.update()

# Zorg ervoor dat het scherm zichtbaar is 
pygame.display.update()

# Wacht totdat het scherm gesloten wordt
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

# Sluit Pygame af
pygame.quit()



