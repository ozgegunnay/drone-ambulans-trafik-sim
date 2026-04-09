import pygame
import random
import os

pygame.init()
WIDTH, HEIGHT = 1000, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Trafik Simulasyonu")
clock = pygame.time.Clock()
FPS = 30

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "png_icons")

num_lanes = 5

def lane_center(n):
    return int(HEIGHT / num_lanes * (n - 0.5))

def load_img(name, w, h):
    img = pygame.image.load(os.path.join(IMAGE_DIR, name)).convert_alpha()
    clean = pygame.Surface((img.get_width(), img.get_height()), pygame.SRCALPHA)
    clean.blit(img, (0, 0))
    return pygame.transform.scale(clean, (w, h))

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

normal_icons = [car2_img, car3_img, car8_img, bus_img,
                truck_img, truck3_img, motor_img, motor2_img]

num_normal_cars = 12
num_front_cars = 5

amb_lane = 3
amb_y_center = float(lane_center(amb_lane))
amb_x = -100.0
amb_speed = 9

drone_x = amb_x + 110.0
drone_y = amb_y_center - 55.0

car_imgs     = [random.choice(normal_icons) for _ in range(num_normal_cars)]
car_x        = [float(random.randint(-400, 800)) for _ in range(num_normal_cars)]
car_y        = [float(lane_center(random.randint(1, num_lanes))) for _ in range(num_normal_cars)]
car_target_y = [car_y[i] for i in range(num_normal_cars)]
car_speed    = [random.uniform(2, 4) for _ in range(num_normal_cars)]
car_timer    = [random.randint(40, 150) for _ in range(num_normal_cars)]
car_drone_reacted = [False] * num_normal_cars

front_imgs    = [random.choice(normal_icons) for _ in range(num_front_cars)]
front_x       = sorted([float(random.randint(100, 800)) for _ in range(num_front_cars)])
front_y       = [float(amb_y_center)] * num_front_cars
front_target  = [float(amb_y_center)] * num_front_cars
front_changed = [False] * num_front_cars
front_speed   = [random.uniform(2, 4) for _ in range(num_front_cars)]

run = True
while run:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    win.fill((50, 50, 50))
    pygame.draw.rect(win, (34, 139, 34), (0, 0, WIDTH, 50))
    pygame.draw.rect(win, (34, 139, 34), (0, HEIGHT - 50, WIDTH, 50))

    for n in range(1, num_lanes):
        y = lane_center(n)
        for x_dash in range(0, WIDTH, 40):
            pygame.draw.line(win, (255, 255, 200), (x_dash, y), (x_dash + 20, y), 2)

    drone_x = amb_x + 110
    drone_y = amb_y_center - 55

    for i in range(num_normal_cars):
        same_lane = abs(car_y[i] - amb_y_center) < 40
        drone_close = abs(car_x[i] - drone_x) < 120 and car_x[i] > drone_x - 20
        if drone_close and same_lane and not car_drone_reacted[i]:
            options = [l for l in range(1, num_lanes + 1) if abs(lane_center(l) - amb_y_center) > 40]
            if options:
                new_lane = random.choice(options)
                car_target_y[i] = float(lane_center(new_lane))
                car_drone_reacted[i] = True
                car_timer[i] = 999

        if not car_drone_reacted[i]:
            car_timer[i] -= 1
            if car_timer[i] <= 0:
                new_lane = random.randint(1, num_lanes)
                car_target_y[i] = float(lane_center(new_lane))
                car_timer[i] = random.randint(40, 150)

        dy = car_target_y[i] - car_y[i]
        if abs(dy) > 1:
            car_y[i] += dy * 0.12
        else:
            car_y[i] = car_target_y[i]

        car_x[i] += car_speed[i]
        if car_x[i] > WIDTH + 150:
            car_x[i] = float(random.randint(-300, -50))
            car_imgs[i] = random.choice(normal_icons)
            car_speed[i] = random.uniform(2, 4)
            car_drone_reacted[i] = False
            car_timer[i] = random.randint(40, 150)
            new_lane = random.randint(1, num_lanes)
            car_y[i] = float(lane_center(new_lane))
            car_target_y[i] = car_y[i]

        h = car_imgs[i].get_height()
        win.blit(car_imgs[i], (int(car_x[i]), int(car_y[i]) - h // 2))

    for j in range(num_front_cars):
        drone_close = drone_x >= front_x[j] - 100 and not front_changed[j]
        if drone_close:
            options = [l for l in range(1, num_lanes + 1) if abs(lane_center(l) - amb_y_center) > 40]
            if options:
                new_lane = random.choice(options)
                front_target[j] = float(lane_center(new_lane))
            front_changed[j] = True
            front_speed[j] += 1

        dy = front_target[j] - front_y[j]
        if abs(dy) > 1:
            front_y[j] += dy * 0.12
        else:
            front_y[j] = front_target[j]

        front_x[j] += front_speed[j]
        if front_x[j] > WIDTH + 150:
            front_x[j] = float(random.randint(-200, -50))
            front_changed[j] = False
            front_speed[j] = random.uniform(2, 4)
            front_imgs[j] = random.choice(normal_icons)
            front_y[j] = float(amb_y_center)
            front_target[j] = float(amb_y_center)

        h = front_imgs[j].get_height()
        win.blit(front_imgs[j], (int(front_x[j]), int(front_y[j]) - h // 2))

    win.blit(ambulance_img, (int(amb_x), int(amb_y_center) - 22))
    amb_x += amb_speed
    win.blit(drone_img, (int(drone_x), int(drone_y)))

    if amb_x > WIDTH + 150:
        amb_x = -120.0
        for j in range(num_front_cars):
            front_x[j] = float(random.randint(100, 800))
            front_changed[j] = False
            front_speed[j] = random.uniform(2, 4)
            front_imgs[j] = random.choice(normal_icons)
            front_y[j] = float(amb_y_center)
            front_target[j] = float(amb_y_center)

    pygame.display.update()

pygame.quit()
