import pygame
from asteroidfield import *
from constants import *
from player import Player, Shot

def main():
        
    pygame.init()
    shots = pygame.sprite.Group()       #Set up a new group in initialization code to contain all shots
    

    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Shot.containers = (shots, drawable, updatable)

    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()
    
    clock = pygame.time.Clock()
    dt = 0
    black = (0, 0, 0)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


    Asteroid.containers = (asteroids, updatable, drawable)
    

    Player.containers = (updatable, drawable)
    player_object = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
       
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        
        screen.fill(black)       
        dt = clock.tick(60) / 1000.0

        for draw_object in drawable:
            draw_object.draw(screen)

        updatable.update(dt)


        for roid in asteroids:
            if roid.collisions(player_object):
                print(f"Game over!")
                pygame.quit()
                return


        for roid in asteroids:
            for shot in shots:
                if roid.collisions(shot): 
                    print("HIT!")
                    roid.split(dt)
                    roid.kill()
                    shot.kill()
                    

        pygame.display.flip()


    clock.tick(60)
    return clock


if __name__ == "__main__":
    main()
