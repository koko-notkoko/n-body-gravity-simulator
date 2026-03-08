import pygame
import numpy
import time
import random
import math

def sigmoid(x):
    return (4 * math.sqrt(x)) - 11

pygame.init()
clock = pygame.time.Clock()

width = 1300
height = 900

amount = 500
gravity = -0.5
speed = 1000

bodies = []
for i in range(amount):
    bodies.append([round(random.random() * width), round(random.random() * height), (random.random() * speed) - (speed/2), (random.random() * speed) - (speed/2), round(random.random()*15) + 10])


screen = pygame.display.set_mode((width, height))
Running = True
while Running:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mousex, mousey = event.pos
            bodies.append([mousex, mousey, 0, 0, 10])
    screen.fill((0,0,0))
    toADD = []
    toKILL = []
    for body in bodies:
        pygame.draw.circle(screen, (255, 255, 255), (body[0], body[1]), sigmoid(body[4]))
        body[0] += body[2]
        body[0] %= width
        body[1] += body[3]
        body[1] %= height

        for other in bodies:
            if other == body:
                continue
            if body in toKILL or other in toKILL:
                continue
            dx = body[0] - other[0]
            dy = body[1] - other[1]
            distance2 = ((dx)**2) + ((dy)**2)
            if distance2 > 810000 + body[4]:
                continue
            if distance2 < (sigmoid(body[4]))**2:
#                avgX = (body[0] + other[0])/2
                if body[4] > other[4]:
                    avgX = body[0]
                    avgY = body[1]
                else:
                    avgX = other[0]
                    avgY = other[1]
#                avgY = (body[1] + other[1])/2
                avgDX = (body[2]*body[4] + other[2]*other[4]) / (body[4] + other[4])
                avgDY = (body[3]*body[4] + other[3]*other[4]) / (body[4] + other[4])
                newWeight = body[4] + other[4]
                toKILL.append(body)
                toKILL.append(other)
                toADD.append([avgX, avgY, avgDX, avgDY, newWeight])
                continue


            #pygame.draw.line(screen, (255, 255, 255), (body[0], body[1]), (other[0], other[1]), 1)
            force = ((other[4])*gravity) / distance2
            body[2] += (force * dx) / body[4]
            body[3] += (force * dy) / body[4]
        body[2] *= 0.995
        body[3] *= 0.995
    for body in toKILL:
        if body in bodies:
            bodies.remove(body)
    for body in toADD:
        bodies.append(body)
    pygame.display.flip()