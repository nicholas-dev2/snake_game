import pygame as game

def draw_menu(screen):
    width, height = screen.get_size()

    logoWidth = 600
    logoHeight, logoX, logoY = 300, (width - logoWidth) // 2, 120

    logo = game.Rect(
        logoX, 
        logoY,
        logoWidth, 
        logoHeight
        ) 

    game.draw.rect(
        screen, 
        (255, 255, 255),
        (logo)
        )

    title = 'Snake Game'

    title_font = game.font.Font(None, 90)

    title_caption = title_font.render(title, True, (0, 0, 0))
    title_rect = title_caption.get_rect(center=logo.center)
    screen.blit(title_caption, title_rect)

    button_font = game.font.Font(None, 55)

    buttonWidth = 250
    buttonHeight, buttonX, buttonY  = 80, (width - buttonWidth) // 2, 600

    button = game.Rect(
        buttonX,
        buttonY,
        buttonWidth,
        buttonHeight
    )

    game.draw.rect(
        screen,
        (255, 255, 255),
        (button)
    )

    text = 'Iniciar'
    caption = button_font.render(text, True, (0, 0, 0))
    textRect = caption.get_rect(center=button.center)
    screen.blit(caption, textRect)

    return button