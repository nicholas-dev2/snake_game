import pygame as game

def out_map(screen, snake):
    width, height = screen.get_size()

    head_x, head_y = snake[0]

    if head_x < 0 or head_x + 60 > width:
        return True

    if head_y < 0 or head_y + 60 > height:
        return True

def itself(snake):
    head = snake[0]
    collision = 0

    for cell in snake:
        if cell == head:
            collision += 1

    if collision > 1:
        return True