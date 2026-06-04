import pygame

 

 

def main():
    pygame.init()

 

    pygame.display.set_caption("Space Invaders")

 

    pantalla = pygame.display. set_mode((800,600))

    reloj = pygame.time.Clock()

    correr = True

 

    while correr:

       pantalla.fill((0,0,0))

 

       for event in pygame.event.get():
            if event.type == pygame.QUIT:
                correr = False

       pygame.display.update() 
       reloj.tick(60)

    pygame.quit()

 

 

if __name__ == "__main__":
    main()