import pygame as game
import menu
import mapa
import snake_module
import fruit
import lose
import game_over
import score

game.init()
width = 1500
height = 780
window = game.display.set_mode((width, height))
clock = game.time.Clock()
screen_mode = 'menu'
run = True
direction = 'up'
move_timer = 0
collision = True
move_delay = 0.12
score_counter = 0

snake_list = [(780, 600), (780, 660)]
fruit_asset = fruit.generate_fruit(window, snake_list)

def restart_game():
    global snake_list, direction, move_timer, move_delay, fruit_asset, score_counter

    snake_list = [(780, 420), (780, 480)]
    direction = 'up'
    move_timer = 0
    move_delay = 0.12
    fruit_asset = fruit.generate_fruit(window, snake_list)
    score_counter = 0

while run:
    change_direction = True
    dt = clock.tick(60) / 1000
    mapa.make_grid(window)

    for event in game.event.get():
        if event.type == game.QUIT:
            run = False

        if event.type == game.KEYDOWN:
            if event.key == game.K_RIGHT:
                if direction != 'left' and change_direction:
                    direction = 'right'
                    change_direction = False

            if event.key == game.K_LEFT:
                if direction != 'right' and change_direction:
                    direction = 'left'
                    change_direction = False

            if event.key == game.K_UP:
                if direction != 'down' and change_direction:
                    direction = 'up'
                    change_direction = False

            if event.key == game.K_DOWN:
                if direction != 'up' and change_direction:
                    direction = 'down'
                    change_direction = False


        elif screen_mode == 'menu':
            if event.type == game.MOUSEBUTTONDOWN and event.button == 1:
                if button.collidepoint(event.pos):
                    screen_mode = 'mapa'

        elif screen_mode == 'game_over':
            if event.type == game.MOUSEBUTTONDOWN and event.button == 1:
                if continue_button.collidepoint(event.pos):
                    screen_mode = 'mapa'
                    restart_game()
                elif exit_button.collidepoint(event.pos):
                    run = False

    if screen_mode == 'menu':
        button = menu.draw_menu(window)

    if screen_mode == 'mapa':

        score.show_score(window, score_counter)

        move_timer, ate_fruit, move_delay = snake_module.move_snake(
            snake_list,
            direction,
            move_timer,
            fruit_asset,
            move_delay
        )

        if ate_fruit:
            fruit_asset = fruit.generate_fruit(window, snake_list)
            score_counter += 1

        fruit.draw_fruit(window, fruit_asset)
        snake_module.draw_snake(window, snake_list)

        if lose.out_map(window, snake_list) or lose.itself(snake_list):
            screen_mode = 'game_over'

        move_timer += dt

    if screen_mode == 'game_over':
        continue_button, exit_button = game_over.game_over(window, score_counter)

    game.display.flip()

game.quit()