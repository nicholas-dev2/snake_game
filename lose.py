import pygame as game

def out_map(screen, snake):
    width, height = screen.get_size()

    head_x, head_y = snake[0]

    #Verifica se a cobra atingiu as bordas laterais do mapa
    if head_x < 0 or head_x + 60 > width:
        return True
    
    #Verifica se a cobra atingiu as bordas superiores e inferiores do mapa
    if head_y < 0 or head_y + 60 > height:
        return True

def itself(snake):
    coordinates = {}

    #Conta quantas vezes uma coordenada apareceu na lista da cobra, se forem mais de duas, ela se bateu
    for cell in snake:
        if cell not in coordinates:
            coordinates[cell] = 1
        else:
            return True