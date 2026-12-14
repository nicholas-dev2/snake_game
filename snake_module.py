import pygame as game

#Ângulo de rotação da cobra
def get_angle(current, next_cell):

    #Compara a posição do segmento atual com o segmento seguinte
    dx = current[0] - next_cell[0]
    dy = current[1] - next_cell[1]

    #Retorna um ângulo baseado nessa direção
    angles = {
        (60, 0): 0,
        (-60, 0): 180,
        (0, 60): 270,
        (0, -60): 90
    }

    return angles[(dx, dy)]


#Desenha a cobra na tela
def draw_snake(screen, snake, direction):

    #Carrega, ajusta e rotaciona os sprites
    head_sprite = game.image.load('assets/snake_head.png')
    body_sprite = game.image.load('assets/snake_body.png')
    tail_sprite = game.image.load('assets/snake_tail.png')

    head_sprite = game.transform.scale(head_sprite, (60, 60))
    body_sprite = game.transform.scale(body_sprite, (60, 60))
    tail_sprite = game.transform.scale(tail_sprite, (60, 60))

    head_sprite = game.transform.rotate(head_sprite, get_angle(snake[0], snake[1]))
    tail_sprite = game.transform.rotate(tail_sprite, get_angle(snake[-1], snake[-2]))

    #Desenha o sprite da cabeça
    screen.blit(
        head_sprite,
        snake[0]
    )    

    #Desenha os sprite do corpo
    for cell in range(1, len(snake) - 1):

        rotated_body = game.transform.rotate(
            body_sprite,
            get_angle(snake[cell], snake[cell + 1])
        )

        screen.blit(rotated_body, snake[cell])

    #Desenha o sprite da cauda
    screen.blit(
        tail_sprite,
        snake[-1]
    )

#Calcula as posições da cobra
def move_snake(snake, direction, move_timer, fruit, move_delay):

    #Verifica o delay
    if move_timer < move_delay:
        return move_timer, False, move_delay

    #Dicionário com incrementos correspondentes para cada direção
    directions = {
        'right': (60, 0),
        'left': (-60, 0),
        'down': (0, 60),
        'up': (0, -60)
    }

    dx, dy = directions[direction]

    head_x, head_y = snake[0]

    #Define a posição da nova cabeça
    new_head = (head_x + dx, head_y + dy)

    #Insere a nova cabeça
    snake.insert(0, new_head)

    #Verifica se a cobra irá comer a maça na próxima movimentação
    ate_fruit = new_head == fruit

    #Se não, remove a cauda
    if not ate_fruit:
        snake.pop()

    #Se sim, aumenta a velocidade da cobra
    else:
        move_delay -= 0.0055

    move_timer -= move_delay

    return move_timer, ate_fruit, move_delay