import pygame
from circleshape import *
from constants import *


class Shot(CircleShape):
    def __init__(self, x, y):   
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 0), self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt




class Player(CircleShape):                           
    def __init__(self, x, y):                        # CONSTRUCTOR  Defines class and what object can do

        super().__init__(x, y, PLAYER_RADIUS)        # Call parents constructor and pass in PLAYER_RADIUS
        self.rotation = 0                            # Initialised new field rotation to 0
        self.timer = 0

        timer = 0

        #another fucking variable
    
    def shoot(self):
        
        self.timer = PLAYER_SHOOT_COOLDOWN
        new_shot = Shot(self.position.x, self.position.y)
        shot_velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED 
        new_shot.velocity = shot_velocity
        #shots.add(new_shot)
        #Playershootcooldown

    
    def triangle(self):                              
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right

        
        return [a, b, c]

    def draw(self, screen):                          # Override draw method of CircleShape, with screen as parameter
        white = (255, 255, 255)
        pygame.draw.polygon(screen, white, self.triangle(), width = 2)


    def rotate(self, dt):
        print(f"Before rotate: rotation={self.rotation}, dt={dt}, PLAYER_TURN_SPEEDD={PLAYER_TURN_SPEED}")
        self.rotation += PLAYER_TURN_SPEED * dt
        print(f"After rotate: rotation={self.rotation}")
 

    def move(self, dt): 

        vector_var = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SPEED * dt
        self.position += vector_var



    def update(self, dt):

        keys = pygame.key.get_pressed()
        print(f"dt: {dt}, rotation: {self.rotation}")

        if keys[pygame.K_a]:
            
            print("A key pressed!")
            self.rotate(-dt)
            

        if keys[pygame.K_d]:
            
            print("D key pressed!")
            self.rotate(dt)
            

        if keys[pygame.K_w]:

            print("W key pressed!")
            self.move(dt)

        if keys[pygame.K_s]:

            print("S key pressed!")
            self.move(-dt)

        if keys[pygame.K_SPACE]:

            print("SPACE BAR pressed")
            if self.timer > 0:
                self.timer -= dt
            
            if self.timer <= 0:      #why less than 0? 
                self.shoot()
            else:
                pass
