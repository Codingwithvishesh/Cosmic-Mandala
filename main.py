import math
import random
import colorsys
import turtle

import recorder

# ------------------------------------------------------------ settings
STEP = 18                      # points drawn before the screen refreshes (smaller = slower drawing)
BG = "#08051a"
STOPS = ["#ffd166", "#ff4d8d", "#9d4dff", "#2de2e6"]     # gold -> pink -> violet -> cyan

random.seed(4)

screen = turtle.Screen()
screen.setup(720, 720)
screen.bgcolor(BG)
screen.title("Cosmic Mandala")
screen.tracer(0)

pen = turtle.Turtle(visible=False)
pen.speed(0)
pen.penup()

recorder.start("cosmic_mandala", every=2, zoom=1.45)


# ------------------------------------------------------------ helpers
def mix(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(p + (q - p) * t) for p, q in zip(ca, cb))


def grad(u):
    """Colour at position u (0..1) of the gold-pink-violet-cyan gradient."""
    u = min(max(u, 0), 0.9999) * (len(STOPS) - 1)
    i = int(u)
    return mix(STOPS[i], STOPS[i + 1], u - i)


_n = 0


def tick(every=STEP):
    global _n
    _n += 1
    if _n % every == 0:
        screen.update()


def stroke(points, color, width=2, every=STEP):
    pen.penup()
    pen.goto(points[0])
    pen.width(width)
    pen.pencolor(color)
    pen.pendown()
    for p in points[1:]:
        pen.goto(p)
        tick(every)
    pen.penup()
    screen.update()


def polar(r, a):
    return r * math.cos(a), r * math.sin(a)


def petal(r0, length, width, angle, n=44):
    """Leaf shaped loop that starts at distance r0 and points outwards at `angle`."""
    pts = []
    for i in range(n + 1):
        t = math.pi * i / n
        x = r0 + length * math.sin(t)
        y = width * math.sin(t) * math.cos(t) * 2
        pts.append((x * math.cos(angle) - y * math.sin(angle),
                    x * math.sin(angle) + y * math.cos(angle)))
    return pts


def dots(count, radius, size, colour, offset=0.0):
    for k in range(count):
        a = offset + 2 * math.pi * k / count
        pen.goto(polar(radius, a))
        pen.dot(size, colour(k / count) if callable(colour) else colour)
        tick(3)
    screen.update()


def star(points, skip, radius, colour, width=2):
    """Star polygon {points/skip}."""
    pts = [polar(radius, 2 * math.pi * ((k * skip) % points) / points - math.pi / 2)
           for k in range(points + 1)]
    stroke(pts, colour, width, 4)


# ------------------------------------------------------------ the mandala
# (petals, start radius, length, width, layers, rotation offset, colour position)
RINGS = [
    (8, 14, 62, 15, 3, 0.0, 0.00),
    (16, 52, 78, 17, 4, 0.5, 0.18),
    (24, 108, 92, 20, 4, 0.0, 0.38),
    (32, 190, 84, 17, 3, 0.5, 0.62),
]


def ring(spec):
    count, r0, length, width, layers, shift, c0 = spec
    for k in range(count):
        angle = 2 * math.pi * (k + shift) / count
        for layer in range(layers):
            s = 0.45 + 0.55 * (layer + 1) / layers
            u = min(c0 + 0.17 * (layer / layers) + 0.04 * math.sin(k * 2 * math.pi / count), 1)
            stroke(petal(r0, length * s, width * s, angle), grad(u), 2)


star(12, 5, 13, STOPS[0])
for i, spec in enumerate(RINGS):
    ring(spec)
    if i == 0:
        dots(16, 82, 5, grad(0.12), 0)
    if i == 1:
        dots(48, 148, 4, lambda u: grad(0.2 + 0.3 * u), 0.03)
    if i == 2:
        star(24, 7, 214, grad(0.5), 1)

# outer lace: chain of overlapping circles + dotted halo
for k in range(36):
    a = 2 * math.pi * k / 36
    cx, cy = polar(292, a)
    stroke([(cx + 34 * math.cos(2 * math.pi * j / 60), cy + 34 * math.sin(2 * math.pi * j / 60))
            for j in range(61)], grad(0.78 + 0.22 * abs(math.sin(a))), 2, STEP * 2)
stroke([polar(332, 2 * math.pi * j / 180) for j in range(181)], grad(1), 3, STEP * 2)
dots(120, 345, 4, lambda u: grad(1 - u), 0)
for ang in range(0, 360, 30):                       # 12 jewels on the outer ring
    pen.goto(polar(332, math.radians(ang)))
    pen.dot(11, "#ffffff")
    pen.dot(6, grad(0.3))
screen.update()

recorder.stop(hold=3)
turtle.done()
