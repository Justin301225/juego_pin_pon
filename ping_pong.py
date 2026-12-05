from pygame import *

init()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, width, height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_r(self):
        keys = key.get_pressed()

        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed

        elif keys[K_DOWN] and self.rect.y < win_height - 150:
            self.rect.y += self.speed

    def update_l(self):
        keys = key.get_pressed()

        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed

        elif keys[K_s] and self.rect.y < win_height - 150:
            self.rect.y += self.speed

back = (200, 255, 255)
win_width = 600
win_height = 500

window = display.set_mode((win_width, win_height))
display.set_caption("Juego de Tenis")

game = True
finish = False
game_over = False

clock = time.Clock()
FPS = 60

racket1 = Player('racket.png', 30, 200, 4, 50, 150)
racket2 = Player('racket.png', 520, 200, 4, 50, 150)
ball = GameSprite('tenis_ball.png', 200, 200, 4, 50, 50)

font.init()
fuente = font.Font(None, 35)

lose1 = fuente.render('¡EL JUGADOR 1 PIERDE!', True, (170, 0, 0))
lose2 = fuente.render('¡EL JUGADOR 2 PIERDE!', True, (170, 0, 0))

win1 = fuente.render('¡EL JUGADOR 1 GANADOR!', True, (0, 200, 0))
win2 = fuente.render('¡EL JUGADOR 2 GANADOR!', True, (0, 200, 0))

gracias_texto = fuente.render('GRACIAS', True, (0, 255, 255))
reiniciar_texto = fuente.render('REINICIAR', True, (255, 255, 255))

boton_reiniciar = Rect(200, 320, 200, 50)

ganador = 0

contador1 = 0
contador2 = 0

speed_x = 3
speed_y = 3

while game:

    for e in event.get():

        if e.type == QUIT:
            game = False

        if e.type == MOUSEBUTTONDOWN and game_over:

            if boton_reiniciar.collidepoint(e.pos):

                ball.rect.x = 200
                ball.rect.y = 200

                contador1 = 0
                contador2 = 0

                speed_x = 3
                speed_y = 3

                finish = False
                game_over = False
                ganador = 0

    if not finish:

        window.fill(back)

        racket1.update_l()
        racket2.update_r()

        ball.rect.x += speed_x
        ball.rect.y += speed_y

        # Rebote con las raquetas
        if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball):
            speed_x *= -1

        # Rebote con los bordes
        if ball.rect.y > win_height - 50 or ball.rect.y < 0:
            speed_y *= -1

        # Punto para jugador 2
        if ball.rect.x < 0:

            contador2 += 1

            ball.rect.x = 275
            ball.rect.y = 225

            speed_x = 3
            speed_y = 3

            if contador2 >= 10:
                finish = True
                game_over = True
                ganador = 2

        # Punto para jugador 1
        if ball.rect.x > win_width:

            contador1 += 1

            ball.rect.x = 275
            ball.rect.y = 225

            speed_x = -3
            speed_y = 3

            if contador1 >= 10:
                finish = True
                game_over = True
                ganador = 1

        # Contadores
        texto_contador1 = fuente.render(f'player1: {contador1}', True, (233, 176, 242))
        texto_contador2 = fuente.render(f'player2: {contador2}', True, (148, 168, 208))

        window.blit(texto_contador1, (20, 10))
        window.blit(texto_contador2, (480, 10))

        racket1.reset()
        racket2.reset()
        ball.reset()

    # Pantalla final
    if game_over:

        window.fill((0, 0, 0))

        if ganador == 1:
            texto_pierde = lose2
            texto_gana = win1

        elif ganador == 2:
            texto_pierde = lose1
            texto_gana = win2

        # AGREGADO - MOSTRAR PUNTAJE FINAL
        texto_puntaje_final = fuente.render(f'PUNTAJE FINAL  player1: {contador1}  -  player2: {contador2}', True, (250, 235, 155))
        window.blit(texto_puntaje_final, (110, 100))

        window.blit(gracias_texto, (230, 150))
        window.blit(texto_gana, (120, 200))
        window.blit(texto_pierde, (120, 250))

        draw.rect(window, (0, 180, 0), boton_reiniciar)
        window.blit(reiniciar_texto, (225, 332))

    display.update()
    clock.tick(FPS)

quit()
