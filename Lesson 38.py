#Write a program to create a Space Invader Game using Pygame Library in Python.
import pygame
import random
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

score = 0
fruits = ['melon.jpg', 'orange.jpg', 'pomegranate.jpg'] 

def generate_fruit(fruit_name):
    try:
        raw_image = pygame.image.load(fruit_name).convert()
        fruit_image = pygame.transform.scale(raw_image, (60, 60))
        fruit_image.set_colorkey((0, 0, 0)) 
    except pygame.error:
        print(f"ERROR: Could not find or load {fruit_name}")
        fruit_image = pygame.Surface((40, 40))
        fruit_image.fill((255, 0, 0))
        
    return {
        'img': fruit_image,
        'x': random.randint(100, WIDTH - 100),
        'y': HEIGHT,
        'speed_x': random.randint(-5, 5),
        'speed_y': random.randint(-18, -12),
        'hit': False
    }

active_fruits = [generate_fruit(random.choice(fruits)) for _ in range(3)]

running = True
while running:
    screen.fill((0, 0, 0))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()

    for fruit in active_fruits:
        fruit['x'] += fruit['speed_x']
        fruit['y'] += fruit['speed_y']
        fruit['speed_y'] += 0.4 
        fruit_rect = screen.blit(fruit['img'], (fruit['x'], fruit['y']))

        if mouse_pressed and fruit_rect.collidepoint(mouse_pos) and not fruit['hit']:
            fruit['hit'] = True
            score += 1
            print(f"Sliced! Score: {score}")

    active_fruits = [f for f in active_fruits if f['y'] < HEIGHT and not f['hit']]
    while len(active_fruits) < 3:
        active_fruits.append(generate_fruit(random.choice(fruits)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()