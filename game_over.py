import pygame as game

def game_over(screen, score):

    width, height = screen.get_size()

    #Define as proporções do balão da mensagem de game over
    message_width = 600
    message_height = 300
    message_x = (width - message_width) // 2
    message_y = 120

    message = game.Rect(
        message_x,
        message_y,
        message_width,
        message_height
    )

    #Desenha o balão na tela
    game.draw.rect(screen, (255, 255, 255), message, border_radius=15)

    #Configura a fonte e o tamanho da mensagem
    title_font = game.font.Font(None, 70)
    score_font = game.font.Font(None, 45)

    message_text = 'Você Perdeu!'
    message_caption = title_font.render(message_text, True, (0, 0, 0))

    #Exibe a mensagem na tela
    screen.blit(
        message_caption,
        message_caption.get_rect(center=message.center)
    )

    #Configura o texto da pontuação
    score_caption = score_font.render(
        f'Score: {score}', True, (0, 0, 0)
    )

    #Exibe o texto na tela
    screen.blit(
        score_caption,
        (score_caption.get_rect(
            center=(message.centerx, message.centery + 35)
        )[0], 330)
    )


    #Configura a dimensão dos botões
    button_width = 200
    button_height = 80
    spacing = 40

    total_width = button_width * 2 + spacing
    start_x = (width - total_width) // 2
    button_y = 600

    continue_button = game.Rect(
        start_x,
        button_y,
        button_width,
        button_height
    )

    exit_button = game.Rect(
        start_x + button_width + spacing,
        button_y,
        button_width,
        button_height
    )

    #Desenha o retângulo dos dois botões na tela
    game.draw.rect(screen, (255, 255, 255), continue_button, border_radius=15)
    game.draw.rect(screen, (255, 255, 255), exit_button, border_radius=15)

    #Configura os textos dos botões
    button_font = game.font.Font(None, 50)

    text_continue = button_font.render('Continuar', True, (0, 0, 0))
    text_exit = button_font.render('Sair', True, (0, 0, 0))

    #Exibe os textos na tela
    screen.blit(
        text_continue,
        text_continue.get_rect(center=continue_button.center)
    )

    screen.blit(
        text_exit,
        text_exit.get_rect(center=exit_button.center)
    )

    #Retorna os botões para interação
    return continue_button, exit_button