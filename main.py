import pygame
import random

class Bubble:
    def __init__(self):
        self.image = pygame.image.load("bubble.png")
        self.image = pygame.transform.scale(self.image, (75, 75))
        self.x = random.randint(0, 640 - self.image.get_width())
        self.y = 0
        self.velocity_y = 3
        self.bursting = False
        self.burst_time = 0

    def move(self):
        if not self.bursting:
            self.y += self.velocity_y

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

    def burst(self):
        self.image = pygame.image.load("burst.png")
        self.image = pygame.transform.scale(self.image, (75, 75))
        self.bursting = True
        self.burst_time = pygame.time.get_ticks()

class PointSystem:
    def __init__(self):
        self.points = 0

    def check_collision(self, bubble, pin_x, pin_y, pin_img, window_height):
        bubble_rect = pygame.Rect(bubble.x, bubble.y, bubble.image.get_width(), bubble.image.get_height())
        pin_rect = pygame.Rect(pin_x, pin_y + 20, pin_img.get_width(), pin_img.get_height()-20)
        if bubble_rect.colliderect(pin_rect):
            self.points += 1
            return "pin"
        if bubble.y + bubble.image.get_height() >= window_height + 10:
            self.points -= 1
            return "ground"
        return None

pygame.init()
window = pygame.display.set_mode((640, 480))

pin = pygame.image.load("pin.png")
pin = pygame.transform.scale(pin, (60, 60))
x = 0
y = 480-pin.get_height()

to_right = False
to_left = False

bubble = Bubble()
pointsystem = PointSystem()

clock = pygame.time.Clock()

BURST_DISPLAY_TIME = 100 

while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                to_left = True
            if event.key == pygame.K_RIGHT:
                to_right = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                to_left = False
            if event.key == pygame.K_RIGHT:
                to_right = False
        if event.type == pygame.QUIT:
            exit()

    velocity_x = 4

    if to_right and x + pin.get_width() < 640:
        x += velocity_x
    if to_left and x > 0:
        x -= velocity_x

    if not bubble.bursting:
        bubble.move()
        result = pointsystem.check_collision(bubble, x, y, pin, 480)
        if result in ("pin", "ground"):
            bubble.burst()
    else:
        # Respawn bubble after bursting effect
        if pygame.time.get_ticks() - bubble.burst_time > BURST_DISPLAY_TIME:
            bubble = Bubble()

    window.fill((0, 0, 0))  
    window.blit(pin, (x, y))
    bubble.draw(window)

    # Draw points in the top left corner
    font = pygame.font.SysFont(None, 36)
    points_text = font.render(f"Points: {pointsystem.points}", True, (255, 255, 255))  
    window.blit(points_text, (500, 10))

    pygame.display.flip()
    clock.tick(60)