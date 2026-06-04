import pygame
from config import constants as cte
# Importar las clases


def main():
    pygame.init()

    pygame.display.set_caption("Space Invaders")

    screen = pygame.display.set_mode((cte.SCR_WIDTH, cte.SCR_HEIGHT))
        
    clock = pygame.time.Clock()
    
    run = True
    
    #Instanciar un objeto de la clase Player    

    #Crear el grupo para las balas    

    while run:
        screen.fill((0, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    #Crear una bala
                    #Agregarla al grupo
        
        keys = pygame.key.get_pressed()
        #Actualizar el movimiento del player
        #Actualizar el movimiento de las balas
        
        #Dibujar las balas
        #Dibujar el player
                    
        pygame.display.update()
        
        clock.tick(60)
        
    pygame.quit()


if __name__ == "__main__":
    main()

    