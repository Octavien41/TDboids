import arcade
import random
import numpy as np
import math

BACKGROUND = arcade.color.ALMOND
IMAGE = "media/arrow-resized.png"
OBSTACLE = "media/obstacle.png"

r = 35 #rayon de détection

class Boid(arcade.Sprite) :

    def __init__(self,pos,v = 2) :
        super().__init__(IMAGE)
        self.width = 20
        self.height = 12
        self.v = v                     #vitesse du boid
        self.center_x = pos[0]
        self.center_y = pos[1]

    def update(self, data_time) :                                               #fonction qui sera appeler à chaque pas de temps
        menace = self.menace()
        self.center_x += self.v*np.cos(np.pi/180*self.angle) + menace[1]
        self.center_y += -self.v*np.sin(np.pi/180*self.angle) + menace[2]       #le signe - viens du fait que l'image soit tournée à 90 °
        self.center_x = self.center_x % 800                                     #on rend le plateau périodique
        self.center_y = self.center_y % 800
        dtheta = random.randint(-2,2)                                           #le boid aura une petite perturbation
        self.angle += dtheta + menace[3]
        if menace[0] :                                                          #on rend le boid transparent quand il détecte quelque chose
            self.alpha = 130
        else : 
            self.alpha = 255
        print('in update')
    
    def menace(self) :                                      #on crée la fonction qui permet de détecter les autres
        b = False
        deltax = 0
        deltay = 0
        dtheta = 0
        window = arcade.get_window()                        #on récupère les listes d'obstacles et boids de la classe window
        for obstacle in window.obstacles :                  #on s'occupe de faire varier l'angle et le déplacement en fonction des voisins
            obx = self.center_x - obstacle.center_x
            oby = self.center_y - obstacle.center_y
            d = (obx**2 + oby **2)**(1/2)
            if d <= r :
                b = True
                deltax += obx*(1-d/r)**2 /2
                deltay += oby*(1-d/r)**2 /2
                dtheta += (math.atan2(deltay,deltax)*180/np.pi)/d
        for boid in window.boids :
            obx = self.center_x - boid.center_x
            oby = self.center_y - boid.center_y
            d = (obx**2 + oby **2)**(1/2)
            if d <= r and d != 0 :
                b = True
                deltax += obx*(1-d/r)**2 /2
                deltay += oby*(1-d/r)**2 /2
                dtheta += (math.atan2(deltay,deltax)*180/np.pi)/d
        return [b,deltax,deltay,dtheta]
           
    def turn_right(self) :
        self.angle += 8
    
    def turn_left(self) :
        self.angle -= 8

class Obstacle(arcade.Sprite) :

    def __init__(self,pos) :
        super().__init__(OBSTACLE)
        self.width = 15
        self.height = 15
        self.center_x = pos[0]
        self.center_y = pos[1]

class Window(arcade.Window):

    def __init__(self):
        super().__init__(800, 800, "My first boid")
        arcade.set_background_color(BACKGROUND)
        self.set_location(800, 100)
        self.boids = None
        self.angle = 90
    
    def setup(self):                                        #on crée nos boids et nos obstacles
        self.boids = arcade.SpriteList()
        grille_boids = [(100 + x * 200, 100 + y * 150) for x in range(4) for y in range(5)]
        for pos in grille_boids :
            self.boids.append(Boid(pos))
        self.obstacles = arcade.SpriteList()
        grille_obs = [(40 + x * 80, 40 + y * 80) for x in range(10) for y in range(10)]
        for pos in grille_obs :
            self.obstacles.append(Obstacle(pos))

    def on_draw(self): 
        self.clear()
        self.boids.draw()
        self.obstacles.draw()

    def on_update(self, delta_time):
        self.boids.update()

    def on_key_press(self, key, modifiers):     #on détermine les actions des flèches
        if key == arcade.key.RIGHT :
            for boid in self.boids :
                boid.turn_right()
        if key == arcade.key.LEFT :
            for boid in self.boids :
                boid.turn_left()
        if key == arcade.key.UP :
            for boid in self.boids :
                boid.v = boid.v*1.2
        if key == arcade.key.DOWN :
            for boid in self.boids :
                boid.v = boid.v/1.2


window = Window()
window.setup()
arcade.run()