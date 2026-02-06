import pygame
from circleshape import CircleShape
# most import the bullit 
from shot import Shot
from constants import LINE_WIDTH, PLAYER_RADIUS, SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_TURN_SPEED, PLAYER_SPEED,PLAYER_SHOOT_SPEED,SHOT_RADIUS,PLAYER_SHOOT_COOLDOWN_SECONDS

class Player(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0
        pass
    # in the Player class to draw a sip 
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
        
    def draw(self,screen):
        white = (255,255,255)
        pygame.draw.polygon(screen,white,self.triangle(),LINE_WIDTH)
    def update(self, dt):
        keys = pygame.key.get_pressed()
        #rotate conter clockwise  
        if keys[pygame.K_a]:
            neg_dt = dt * -1
            self.rotation = self.rotation +  (PLAYER_TURN_SPEED * neg_dt)
        #rotate clockwise
        if keys[pygame.K_d]:
            self.rotation = self.rotation +  (PLAYER_TURN_SPEED * dt)
        # move foward 
        if keys[pygame.K_w]:
            unit_vector = pygame.Vector2(0, 1)
            rotated_vector = unit_vector.rotate(self.rotation)
            rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
            self.position += rotated_with_speed_vector
        # move backword 
        if keys[pygame.K_s]:
            neg_dt = dt * -1
            unit_vector = pygame.Vector2(0, 1)
            rotated_vector = unit_vector.rotate(self.rotation)
            rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * neg_dt
            self.position += rotated_with_speed_vector
        # shot gun with space 
        if keys[pygame.K_SPACE]:
            if self.timer >= PLAYER_SHOOT_COOLDOWN_SECONDS:
                shot = Shot(self.position.x, self.position.y)
                shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
                self.timer = 0
            else:
                self.timer += dt


