import math
import pygame as pg

from config import (
    CHEESE,
    CHEESE_WARM,
    CRUST,
    CRUST_DARK,
    CRUST_LIGHT,
    PLATE,
    PLATE_RIM,
    SAUCE,
    SAUCE_DARK,
)
from objects.toppings import (
    draw_basil_leaf,
    draw_pepperoni_slice,
    draw_tomato_slice,
)


def draw_wavy_cheese(surface, center, base_radius):
    cx, cy = center
    points = []
    steps = 120
    for i in range(steps):
        theta = (2 * math.pi * i) / steps
        wave = (
            5.5 * math.sin(theta * 8)
            + 3.0 * math.cos(theta * 13 + 0.7)
            + 1.8 * math.sin(theta * 5 - 0.4)
        )
        r = base_radius + wave
        points.append((cx + math.cos(theta) * r, cy + math.sin(theta) * r))

    shadow_pts = [(px + 2, py + 3) for px, py in points]
    pg.draw.polygon(surface, CHEESE_WARM, shadow_pts)
    pg.draw.polygon(surface, CHEESE, points)


def draw_pizza(surface, center, radius, pepperonis, basil_items, tomato_items):
    x, y = center

    # 皿
    pg.draw.circle(surface, (214, 205, 188), (x + 22, y + 28), radius + 22)
    pg.draw.circle(surface, PLATE, center, radius + 20)
    pg.draw.circle(surface, PLATE_RIM, (x + 4, y + 5), radius + 16, 4)

    # 分厚くなった耳
    pg.draw.circle(surface, (206, 196, 178), (x + 8, y + 12), radius + 3)
    pg.draw.circle(surface, CRUST, center, radius)
    pg.draw.circle(surface, CRUST_DARK, (x + 4, y + 5), radius - 3, 9)
    pg.draw.circle(surface, CRUST_LIGHT, (x - 6, y - 6), radius - 16, 12)

    # トマトソース（耳の幅を広げたため radius - 34 に変更）
    sauce_r = radius - 34
    pg.draw.circle(surface, SAUCE_DARK, (x + 2, y + 3), sauce_r + 1)
    pg.draw.circle(surface, SAUCE, center, sauce_r)

    # チーズ（耳・ソースに合わせて radius - 54 に調整）
    draw_wavy_cheese(surface, center, radius - 54)

    for px, py in pepperonis:
        draw_pepperoni_slice(surface, (int(x + px), int(y + py)))

    for tx, ty, rot_angle in tomato_items:
        draw_tomato_slice(surface, (int(x + tx), int(y + ty)), rot_angle)

    for bx, by, rot_angle in basil_items:
        draw_basil_leaf(surface, (int(x + bx), int(y + by)), rot_angle)
