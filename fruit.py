import pygame as game
import random

def generate_fruit(screen, snake):
    width, height = screen.get_size()
    cell_side = 60

    while True:
        fruit_x = random.randrange(60, width - 60, cell_side)
        fruit_y = random.randrange(60, height - 60, cell_side)

        fruit = (fruit_x, fruit_y)

        if fruit not in snake:
            break

    return fruit

def draw_fruit(screen, fruit):
    game.draw.circle(
        screen,
        (255, 0, 0),
        (fruit[0] + 30, fruit[1] + 30),
        30
    )
