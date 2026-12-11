import pygame as game

def make_grid(screen):

    width, height = screen.get_size()
    cell_side = 60

    x = 0
    y = 0

    columns = width // cell_side
    rows = height // cell_side

    light = (77, 140, 87)
    dark = (0, 100, 0)

    y = 0

    for row in range(rows):
        x = 0
        for col in range(columns):
            if (row + col) % 2 == 0:
                color = light
            else:
                color = dark

            game.draw.rect(screen, color, (x, y, cell_side, cell_side))
            x += cell_side

        y += cell_side