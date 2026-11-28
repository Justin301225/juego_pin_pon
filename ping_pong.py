from pygame import *

class GameSprite(sprite.Sprite):
      def __init__(self,player_image,player_x,player_y,player_speed, width, height):
            self.image = transform.scale(image.load(player_image),(width,height))
            self.speed = player_speed

            self.rect = self.image.get_rect()
            self.rect.x = player_x
            self.rect.y = player_y

      def reset(self):
            window.blit(((self.image)),(self.rect.x,self.rect.y))

class Player(GameSprite):
      def update_r(self):
            keys = key.get_pressed()
            if keys[K_UP] and self.rect.y > 5:
                  self.rect.y -= self.speed
            elif keys[K_DOWN] and self.rect.y < win_height - 80:
                  self.rect.y += self.speed 

      def update_l(self):
            keys = key.get_pressed()
            if keys[K_w] and self.rect.y > 5:
                  self.rect.y -= self.speed
            elif keys[K_s] and self.rect.y < win_height - 80:
                  self.rect.y += self.speed 

back = (200,255,255)
win_width = 600
win_height = 500
window = display.set_mode((win_width,win_height))
window.fill(back)

game= True
finish = False
clock = time.Clock()
FPS = 60

racket1 = Player('racket.png', 30, 200, 4, 50, 150)
racket2 = Player('racket.png', 520, 200, 4,50, 150)
ball = GameSprite('tenis_ball.png', 200, 200, 4, 50, 50)

font.init()
font = font.Font(None, 35)
lose1 = font.render('¡EL JUGADOR 1 PIERDE!',True, (170, 0, 0))
lose2 = font.render('¡EL JUGADOR 2 PIERDE!',True, (170, 0, 0))
win1 = font.render('¡EL JUGADOR 1 GANADOR!',True, (0, 200, 0))
win2 = font.render('¡EL JUGADOR 2 GANADOR!',True, (0, 200, 0))

gracias_texto  = font.render('GRACIAS',True, (0, 255, 255))
reiniciar_texto = font.render('REINICIAR',True,50)
boton_reiniciar = Rect(200, 320, 200, 50)
game_over = False
ganador = 0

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
                        finish = False
                        game_over = False

      if finish != True:
            window.fill(back)
            racket1.update_l()
            racket2.update_r()
            ball.rect.x += speed_x
            ball.rect.y += speed_y

            if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball):
                  speed_x *= -1
                  speed_y *= 1

            if ball.rect.y > win_height-50 or ball.rect.y < 0:
                  speed_y *= -1

            if ball.rect.x < 0:
                  finish = True
                  window.blit(lose1, (300, 200))
                  window.blit(win2, (300, 250))
                  window.blit(gracias_texto,(120, 155 ))
                  game_over = True
                  ganador = 2
            if ball.rect.x > win_width:
                  finish = True
                  window.blit(lose2, (300, 200))
                  window.blit(win1, (300, 250))
                  window.blit(gracias_texto,(120, 155))
                  game_over = True
                  ganador = 1

            racket1.reset()
            racket2.reset()
            ball.reset()

      if game_over:
            window.fill((0, 0, 0))
            if ganador == 1 :
                  texto_pierdel =lose2
                  texto_gana = win1
                 
            elif ganador == 2 :
                  texto_pierdel =lose1
                  texto_gana = win2
                        
            window.blit(texto_pierdel, (120, 250))
            window.blit(texto_gana, (120, 200))
            window.blit(gracias_texto, (120, 150))
            draw.rect(window, (0, 180, 0), boton_reiniciar)
            window.blit(reiniciar_texto, (235, 332))

      display.update()
      clock.tick(FPS)
