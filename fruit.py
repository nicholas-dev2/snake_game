import pygame as game
import random

def generate_fruit(screen, snake):
    width, height = screen.get_size()
    cell_side = 60

    #Gera duas coordenadas no intervalo das dimensões da tela
    while True:
        fruit_x = random.randrange(60, width - 60, cell_side)
        fruit_y = random.randrange(60, height - 60, cell_side)

        fruit = (fruit_x, fruit_y)

        #Verifica se a fruta não será gerada dentro da cobra
        if fruit not in snake:
            break

    return fruit

#Carrega o sprite e desenha ele nas posições selecionadas
def draw_fruit(screen, fruit):
    fruit_sprite = game.image.load('assets/apple.png').convert_alpha()
    screen.blit(fruit_sprite, fruit)