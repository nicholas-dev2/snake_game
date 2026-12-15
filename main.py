import pygame as game
import menu
import mapa
import snake_module
import fruit
import lose
import game_over
import score

#Inicialização do jogo
game.init()

#Definições da tela
width = 1500
height = 780
window = game.display.set_mode((width, height))
game.display.set_caption("Snake Game")


#Variáveis de controle
clock = game.time.Clock()
screen_mode = 'menu'
run = True
direction = 'up'
move_timer = 0
move_delay = 0.15
score_counter = 0

#Variáveis da cobra e da fruta
snake_list = [(780, 420), (780, 480)]
fruit_asset = fruit.generate_fruit(window, snake_list)

#Reinicialização do jogo
def restart_game():
    global snake_list, direction, move_timer, move_delay, fruit_asset, score_counter

    snake_list = [(780, 420), (780, 480)]
    direction = 'up'
    move_timer = 0
    move_delay = 0.15
    fruit_asset = fruit.generate_fruit(window, snake_list)
    score_counter = 0

#Game loop
while run:
    change_direction = True
    dt = clock.tick(60) / 1000
    mapa.make_grid(window)

    #Fecha a janela
    for event in game.event.get():
        if event.type == game.QUIT:
            run = False

        #Eventos de mudança de direção
        if event.type == game.KEYDOWN:
            if event.key == game.K_d:
                if direction != 'left' and change_direction:
                    direction = 'right'
                    change_direction = False

            if event.key == game.K_a:
                if direction != 'right' and change_direction:
                    direction = 'left'
                    change_direction = False

            if event.key == game.K_w:
                if direction != 'down' and change_direction:
                    direction = 'up'
                    change_direction = False

            if event.key == game.K_s:
                if direction != 'up' and change_direction:
                    direction = 'down'
                    change_direction = False

        #Controle do botão 'iniciar' menu inicial
        elif screen_mode == 'menu':
            if event.type == game.MOUSEBUTTONDOWN and event.button == 1:
                if button.collidepoint(event.pos):
                    screen_mode = 'mapa'

        #Controle dos botões do menu de fim de jogo
        elif screen_mode == 'game_over':
            if event.type == game.MOUSEBUTTONDOWN and event.button == 1:
                if continue_button.collidepoint(event.pos):
                    screen_mode = 'mapa'
                    restart_game()
                elif exit_button.collidepoint(event.pos):
                    run = False

    #Desenha o menu inicial
    if screen_mode == 'menu':
        button = menu.draw_menu(window)

    #Controla a lógica do jogo
    if screen_mode == 'mapa':

        #Mostra o score
        score.show_score(window, score_counter)

        #Move a cobra e retorna os valores necessários para controlar a lógica
        move_timer, ate_fruit, move_delay = snake_module.move_snake(
            snake_list,
            direction,
            move_timer,
            fruit_asset,
            move_delay
        )

        #Verifica a colisão
        if ate_fruit:
            #Gera uma nova fruta e aumengta o score
            fruit_asset = fruit.generate_fruit(window, snake_list)
            score_counter += 1

        #Desenha a fruta e a cobra
        fruit.draw_fruit(window, fruit_asset)
        snake_module.draw_snake(window, snake_list, direction)

        #Verifica se o jogador perdeu
        if lose.out_map(window, snake_list) or lose.itself(snake_list):
            screen_mode = 'game_over'

        #Atualiza o tempo
        move_timer += dt

    #Desenha o botão de game over
    if screen_mode == 'game_over':
        continue_button, exit_button = game_over.game_over(window, score_counter)

    game.display.flip()

game.quit()