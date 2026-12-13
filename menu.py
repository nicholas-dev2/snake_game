import pygame as game

def draw_menu(screen):
    width = screen.get_size()[0]

    logo_width = 600
    logo_height, logo_x, logo_y = 300, (width - logo_width) // 2, 120


    #Define as dimensões do retângulo do logo
    logo = game.Rect(
        logo_x, 
        logo_y,
        logo_width, 
        logo_height
        ) 

    #Desenha o retângulo do logo
    game.draw.rect(
        screen, 
        (255, 255, 255),
        (logo),
        border_radius=15
        )

    title = 'Snake Game'

    title_font = game.font.Font(None, 90)

    title_caption = title_font.render(title, True, (0, 0, 0))
    title_rect = title_caption.get_rect(center=logo.center)

    #Desenha o título na tela
    screen.blit(title_caption, title_rect)

    button_font = game.font.Font(None, 55)

    button_width = 250
    button_height, buttonX, buttonY  = 80, (width - button_width) // 2, 600

    #Define as dimensões do botão de iniciar
    button = game.Rect(
        buttonX,
        buttonY,
        button_width,
        button_height
    )

    #Desenha o botão na tela
    game.draw.rect(
        screen,
        (255, 255, 255),
        (button),
        border_radius=15
    )

    text = 'Iniciar'
    caption = button_font.render(text, True, (0, 0, 0))
    text_rect = caption.get_rect(center=button.center)

    #Desenha o texto do botão na tela
    screen.blit(caption, text_rect)

    #Retorna os botões para interação
    return button