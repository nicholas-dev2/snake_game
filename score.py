import pygame as game

def show_score(screen, score):

    #Define o texto com base na pontuação do jogador
    score_text = f'Score: {score}'
    font = game.font.Font(None, 55)
    score_caption = font.render(score_text, True, (255, 255, 255))

    #Exibe a pontuação na tela
    screen.blit(
        score_caption, (30, 30)
    )