# perfect_heart_with_name.py
import turtle
import math
import time
import colorsys

# --- Screen setup ---
screen = turtle.Screen()
screen.title("Beautiful Heart Animation 💖")
screen.bgcolor("black")
screen.tracer(0)

# --- Turtle setup ---
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(3)

# --- Heart path ---
def heart_path(size):
    points = []
    for angle in range(0, 360):
        rad = math.radians(angle)
        x = size * 16 * math.sin(rad)**3
        y = size * (13*math.cos(rad) - 5*math.cos(2*rad)
                    - 2*math.cos(3*rad) - math.cos(4*rad))
        points.append((x, y))
    return points

def draw_heart(points, color):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.color(color)
    t.begin_fill()
    for (x, y) in points:
        t.goto(x, y)
    t.end_fill()

# --- Prepare points ---
points = heart_path(10)

hue = 0
pulse = 1
direction = 1

# --- Animation loop ---
while True:
    t.clear()
    hue += 0.01
    if hue > 1:
        hue = 0
    color = colorsys.hsv_to_rgb(hue, 1, 1)

    # Heartbeat pulse
    pulse += 0.04 * direction
    if pulse > 1.2 or pulse < 0.9:
        direction *= -1

    # Draw heart (upright)
    scaled_points = [(x*pulse, y*pulse) for x, y in points]
    draw_heart(scaled_points, color)

    # Soft glow outline
    for glow in range(3):
        t.pensize(2)
        t.color(color)
        draw_heart([(x*(pulse+glow*0.015), y*(pulse+glow*0.015))
                    for x, y in points], color)

    # Write name in the middle
    t.penup()
    t.goto(0, -20)  # adjust vertical position
    t.color("white")
    t.write("Anushka", align="center", font=("Arial", 28, "bold"))

    screen.update()
    time.sleep(0.02)
