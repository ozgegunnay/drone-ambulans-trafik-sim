import pygame
import random
import os

pygame.init()
WIDTH, HEIGHT = 1200, 500
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Trafik Simulasyonu")
clock = pygame.time.Clock()
FPS = 30

IMAGE_DIR = os.path.dirname(os.path.abspath(__file__))

num_lanes = 5
ROAD_TOP = 50
ROAD_BOTTOM = HEIGHT - 50

def lane_center(n):
    road_height = ROAD_BOTTOM - ROAD_TOP
    return ROAD_TOP + int(road_height / num_lanes * (n - 0.5))

def load_img(name, w, h):
    return pygame.transform.scale(
        pygame.image.load(os.path.join(IMAGE_DIR, name)).convert_alpha(), (w, h)
    )

ambulance_img = load_img("ambulance2.png", 90, 45)
drone_img     = load_img("drone3.png", 35, 35)
car2_img      = load_img("car2.png", 60, 35)
car3_img      = load_img("car3.png", 60, 35)
car8_img      = load_img("car8.png", 60, 35)
bus_img       = load_img("bus.png", 100, 45)
truck_img     = load_img("truck.png", 100, 45)
truck3_img    = load_img("truck3.png", 100, 45)
motor_img     = load_img("motor.png", 45, 30)
motor2_img    = load_img("motor2.png", 45, 30)

normal_icons = [car2_img, car3_img, car8_img, bus_img, truck_img, truck3_img, motor_img, motor2_img]

class Vehicle:
    def __init__(self, is_front=False):
        self.img = random.choice(normal_icons)
        self.w = self.img.get_width()
        self.h = self.img.get_height()
        self.lane = random.randint(1, num_lanes)
        self.y = float(lane_center(self.lane))
        self.target_y = self.y
        self.speed = random.uniform(2, 5)
        if is_front:
            self.x = float(random.randint(200, 700))
            self.speed = random.uniform(3, 5)
        else:
            self.x = float(random.randint(-600, 500))
        self.lane_change_timer = random.randint(60, 200)
        self.is_front = is_front
        self.lane_changed = False

    def update(self, drone_x):
        if self.is_front:
            if drone_x >= self.x - 80 and not self.lane_changed:
                new_lane = random.choice([l for l in range(1, num_lanes+1) if l != self.lane])
                self.lane = new_lane
                self.target_y = float(lane_center(new_lane))
                self.lane_changed = True
                self.speed += 2
            self.x += self.speed
        else:
            self.lane_change_timer -= 1
            if self.lane_change_timer <= 0:
                new_lane = random.choice([l for l in range(1, num_lanes+1) if l != self.lane])
                self.lane = new_lane
                self.target_y = float(lane_center(new_lane))
                self.lane_change_timer = random.randint(60, 200)
            self.x += self.speed
        dy = self.target_y - self.y
        if abs(dy) > 1:
            self.y += dy * 0.1
        else:
            self.y = self.target_y
        if self.x > WIDTH + 150:
            self.x = float(random.randint(-300, -50))
            self.lane = random.randint(1, num_lanes)
            self.y = float(lane_center(self.lane))
            self.target_y = self.y
            self.lane_changed = False
            self.speed = random.uniform(2, 5)
            self.img = random.choice(normal_icons)

    def draw(self, surface):
        surface.blit(self.img, (int(self.x), int(self.y) - self.h // 2))

normal_vehicles = [Vehicle(is_front=False) for _ in range(12)]
front_vehicles  = [Vehicle(is_front=True)  for _ in range(5)]

amb_x = -120.0
amb_speed = 6
amb_lane = 3
amb_y = float((lane_center(amb_lane) + lane_center(amb_lane + 1)) // 2)

run = True
while run:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    win.fill((60, 60, 60))
    pygame.draw.rect(win, (34, 139, 34), (0, 0, WIDTH, ROAD_TOP))
    pygame.draw.rect(win, (34, 139, 34), (0, ROAD_BOTTOM, WIDTH, HEIGHT - ROAD_BOTTOM))

    for n in range(1, num_lanes):
        y = lane_center(n)
        for x_dash in range(0, WIDTH, 40):
            pygame.draw.line(win, (255, 255, 200), (x_dash, y), (x_dash + 20, y), 2)

    drone_x = amb_x + 110
    drone_y = amb_y - 55

    for v in normal_vehicles:
        v.update(drone_x)
        v.draw(win)
    for v in front_vehicles:
        v.update(drone_x)
        v.draw(win)

    win.blit(ambulance_img, (int(amb_x), int(amb_y) - 22))
    win.blit(drone_img, (int(drone_x), int(drone_y)))
    amb_x += amb_speed

    if amb_x > WIDTH + 150:
        amb_x = -120.0
        for v in front_vehicles:
            v.x = float(random.randint(200, 700))
            v.lane_changed = False
            v.speed = random.uniform(3, 5)
            v.img = random.choice(normal_icons)

    pygame.display.update()

pygame.quit()
