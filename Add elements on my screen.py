import pygame

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pygame Elements Example")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

rect_width = 100
rect_height = 50
rect_x = (SCREEN_WIDTH - rect_width) // 2  
rect_y = (SCREEN_HEIGHT - rect_height) // 2 
rectangle = pygame.Rect(rect_x, rect_y, rect_width, rect_height)

font = pygame.font.Font(None, 36) 
text_content = "Hello Mam, SUPRISE!!! I finished the code!!!"
text_color = WHITE
text_surface = font.render(text_content, True, text_color) 
text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLUE)

    pygame.draw.rect(screen, RED, rectangle)

    screen.blit(text_surface, text_rect)

    pygame.display.flip()

pygame.quit()