import pygame as game

def draw_snake(screen, snake):

    width, height = screen.get_size()

    for cell in snake:
        game.draw.rect(
            screen,
            (0, 0, 255),
            (
                cell[0],
                cell[1],
                60,
                60
            )
        )

def move_snake(snake, direction, move_timer, fruit, move_delay):

    if move_timer < move_delay:
        return move_timer, False, move_delay

    directions = {
        'right': (60, 0),
        'left': (-60, 0),
        'down': (0, 60),
        'up': (0, -60)
    }

    dx, dy = directions[direction]

    head_x, head_y = snake[0]

    new_head = (head_x + dx, head_y + dy)

    snake.insert(0, new_head)

    ate_fruit = new_head == fruit

    if not ate_fruit:
        snake.pop()

    else:
        move_delay -= 0.006

    move_timer -= move_delay

    return move_timer, ate_fruit, move_delay