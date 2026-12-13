import pygame as game

def make_grid(screen):

    width, height = screen.get_size()

    #Define o tamanho da célula
    cell_side = 60

    #Calcula a quantidade de linhas e colunas
    columns = width // cell_side
    rows = height // cell_side

    #Define as cores dos quadrados
    light = (77, 140, 87)
    dark = (0, 100, 0)

    #Posição vertical
    y = 0

    #Loop que gera os quadrados
    for row in range(rows):

        #Posição horizontal
        x = 0

        for col in range(columns):

            #Define a cor gerando o efeito quadriculado
            if (row + col) % 2 == 0:
                color = light
            else:
                color = dark

            game.draw.rect(screen, color, (x, y, cell_side, cell_side))

            #Passa para a próxima coluna
            x += cell_side

        #Passa para a próxima linha
        y += cell_side