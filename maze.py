from pygame import *
' ' 'Clases requeridas' ' '

#clase padre para los objetos
# sprite.Sprite es utilizado para heredar la propiedad de colisiones 
class GameSprite(sprite.Sprite):
    #Constructor de clase
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
    
        #Cada objeto debe almacenar la propiedad image
        self.image = transform.scale(image.load(player_image), (50, 50))
        self.speed = player_speed
 
        #cada objeto debe tener la propiedad rect - el rectángulo en el que se encuentra
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):

    def update(self):
        key_pressed = key.get_pressed()
        if key_pressed[K_UP]:
            self.rect.y -=5
        if key_pressed[K_DOWN]:
            self.rect.y  +=5
        if key_pressed[K_LEFT]:
            self.rect.x  -=5
        if key_pressed[K_RIGHT]:
            self.rect.x  +=5
class Enemy (GameSprite):
    side = "left"
    def update(self):
        if self.rect.x <= 150:
            self.side = "right"
        if self.rect.x >= win_width - 85:
            self.side = "left"
        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed       

class Enemy2 (GameSprite):
    side = "left"
    def update(self):
        if self.rect.x <= 200:
            self.side = "right"
        if self.rect.x >= win_width - 100:
            self.side = "left"
        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed       


class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):

        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.width = wall_width
        self.height = wall_height


        self.image = Surface([self.width, self.height])
        self.image.fill((color_1, color_2, color_3))

        self.rect = self.image.get_rect()
        self.rect = Rect(wall_x,wall_y, wall_width, wall_height)


    def draw_wall(self):
        draw.rect(window,(self.color_1, self.color_2, self.color_2, self.color_3, ), (self.rect.x, self.rect.y, self.width, self.height))
#Escena del juego:
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze")
background = transform.scale(image.load("background_avso.jpg"), (win_width, win_height))

# Objetos de la clase GameSprite      
packman = Player('PpHERO3.png', 5, win_height - 80, 4)
monster = Enemy('OrKo.png', win_width - 80, 80, 2)
monster2 = Enemy2('OrKo.png', win_width - 150, 300, 4)
final = GameSprite('treasure.png', win_width - 120, win_height - 80, 0)
w1 = Wall(143, 44, 14, 150, 60, 400, 15)
w2 = Wall(250, 100, 15, 150, 60, 15, 450)
w3 = Wall(200, 44, 12, 240, 200, 500, 15)
w4 = Wall(150, 50, 32, 160, 400, 400, 20)
Finish = False
# Variable de control
game = True

# Crear el objeto de la clase Clock
clock = time.Clock()
FPS = 60

# Música se inicializa, se carga la música que deseamos y la reproducimos para que se escuche
mixer.init()
mixer.music.load('light.ogg')
mixer.music.play(-1)


money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')



while game: 

    # Darle click al tache de la pantalla y que se cierre el programa
    for e in event.get():
        if e.type == QUIT:
            game = False            
    if Finish ==False:

        window.blit(background, (0, 0))

        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()
        w4.draw_wall()
        monster.reset()
        monster.update()
        monster2.reset()
        monster2.update()
        packman.reset()
        packman.update()
        final.reset()


        if sprite.collide_rect(packman,monster) or sprite.collide_rect(packman, w1) or sprite.collide_rect(packman, w2) or sprite.collide_rect(packman, w3) or sprite.collide_rect(packman, w4):
            Finish = True
            window.blit(transform.scale(image.load('derrota.webp'),(700,500)),(0,0))
            kick.play()
            mixer.stop()        


        if sprite.collide_rect(packman, final):
            Finish = True
            window.blit(transform.scale(image.load('victoria.webp'),(700,500)),(0,0))
            money.play()


    display.update()
    clock.tick(FPS)