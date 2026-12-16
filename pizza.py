import pygame as pg
import math
import random

DISP_W, DISP_H = 900, 650

BACKGROUND = (238, 232, 220)
CRUST = (176, 102, 48)
CRUST_DARK = (134, 70, 28)
CRUST_LIGHT = (194, 122, 62)
SAUCE = (204, 46, 28)
SAUCE_DARK = (162, 30, 18)
CHEESE = (247, 194, 88)
CHEESE_WARM = (232, 166, 62)

PEPPERONI = (168, 52, 42)
PEPPERONI_DARK = (118, 30, 26)
PEPPERONI_FAT = (235, 195, 175)

BASIL = (74, 133, 75)
BASIL_DARK = (48, 92, 49)
BASIL_VEIN = (180, 205, 125)

TOMATO = (226, 54, 42)
TOMATO_DARK = (175, 32, 24)
TOMATO_CORE = (242, 118, 82)
TOMATO_SEED = (255, 224, 145)

PLATE = (255, 255, 255)
PLATE_RIM = (235, 229, 218)


def generate_toppings(
    radius,
    pepperoni_count=6,
    basil_count=8,
    tomato_count=6,
    min_dist=40,
):
    # 耳が厚くなった分、トッピングの配置範囲を少し内側にする
    cheese_limit = radius - 66
    placed = []
    pepperonis = []
    basil_items = []
    tomato_items = []

    def pick_point(margin):
        limit = max(10, cheese_limit - margin)
        for _ in range(250):
            angle = random.uniform(0, 2 * math.pi)
            r = math.sqrt(random.random()) * limit
            px = math.cos(angle) * r
            py = math.sin(angle) * r

            if all(math.hypot(px - ox, py - oy) >= min_dist for ox, oy in placed):
                placed.append((px, py))
                return (px, py)

        angle = random.uniform(0, 2 * math.pi)
        r = math.sqrt(random.random()) * limit
        return (math.cos(angle) * r, math.sin(angle) * r)

    for _ in range(pepperoni_count):
        pepperonis.append(pick_point(margin=16))

    for _ in range(basil_count):
        bx, by = pick_point(margin=16)
        rot_angle = random.uniform(0, 360)
        basil_items.append((bx, by, rot_angle))

    for _ in range(tomato_count):
        tx, ty = pick_point(margin=16)
        rot_angle = random.uniform(0, 360)
        tomato_items.append((tx, ty, rot_angle))

    return pepperonis, basil_items, tomato_items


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


def draw_pepperoni_slice(surface, pos):
    px, py = pos
    pg.draw.circle(surface, (0, 0, 0), (px + 2, py + 2), 21)
    pg.draw.circle(surface, PEPPERONI_DARK, (px, py), 21)
    pg.draw.circle(surface, PEPPERONI, (px - 1, py - 1), 18)

    fat_offsets = [(-6, -5), (5, -4), (-2, 6), (6, 5), (-7, 3)]
    for ox, oy in fat_offsets:
        pg.draw.circle(surface, PEPPERONI_FAT, (px + ox, py + oy), 2)


def draw_tomato_slice(surface, center_pos, angle):
    size = 44
    surf = pg.Surface((size, size), pg.SRCALPHA)
    cx, cy = size // 2, size // 2
    r = 16

    pg.draw.circle(surf, TOMATO_DARK, (cx, cy), r)
    pg.draw.circle(surf, TOMATO, (cx - 1, cy - 1), r - 2)

    for i in range(4):
        ang = math.radians(i * 90 + 45)
        sx = int(cx + math.cos(ang) * 6)
        sy = int(cy + math.sin(ang) * 6)
        pg.draw.circle(surf, TOMATO_CORE, (sx, sy), 4)
        pg.draw.circle(surf, TOMATO_SEED, (sx, sy), 2)

    pg.draw.circle(surf, (255, 220, 210), (cx - 6, cy - 6), 2)

    rotated = pg.transform.rotate(surf, angle)
    rect = rotated.get_rect(center=center_pos)

    shadow_surf = pg.Surface(rotated.get_size(), pg.SRCALPHA)
    pg.draw.circle(
        shadow_surf,
        (0, 0, 0, 45),
        (shadow_surf.get_width() // 2, shadow_surf.get_height() // 2),
        r,
    )
    surface.blit(shadow_surf, (rect.x + 2, rect.y + 3))
    surface.blit(rotated, rect)


def draw_basil_leaf(surface, center_pos, angle):
    leaf_w, leaf_h = 18, 30
    pad = 10
    surf_w = leaf_w + pad * 2
    surf_h = leaf_h + pad * 2

    leaf_surf = pg.Surface((surf_w, surf_h), pg.SRCALPHA)
    cx, cy = surf_w // 2, surf_h // 2

    pg.draw.ellipse(
        leaf_surf,
        (0, 0, 0, 45),
        (cx - leaf_w // 2 + 2, cy - leaf_h // 2 + 3, leaf_w, leaf_h),
    )
    pg.draw.ellipse(
        leaf_surf,
        BASIL,
        (cx - leaf_w // 2, cy - leaf_h // 2, leaf_w, leaf_h),
    )
    pg.draw.ellipse(
        leaf_surf,
        (98, 158, 96),
        (cx - leaf_w // 2 + 3, cy - leaf_h // 2 + 3, leaf_w - 8, leaf_h - 10),
    )
    pg.draw.line(leaf_surf, BASIL_DARK, (cx + 1, cy - 9), (cx + 1, cy + 11), 2)
    pg.draw.line(leaf_surf, BASIL_VEIN, (cx, cy - 10), (cx, cy + 10), 2)

    rotated_surf = pg.transform.rotate(leaf_surf, angle)
    rect = rotated_surf.get_rect(center=center_pos)
    surface.blit(rotated_surf, rect)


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


def main():
    pg.init()
    pg.display.set_caption("Divide Foods")
    screen = pg.display.set_mode((DISP_W, DISP_H))
    clock = pg.time.Clock()

    pizza_center = (DISP_W // 2, DISP_H // 2)
    pizza_radius = 210
    pepperonis, basil_items, tomato_items = generate_toppings(pizza_radius)

    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN and event.key == pg.K_r:
                pepperonis, basil_items, tomato_items = generate_toppings(pizza_radius)

        screen.fill(BACKGROUND)
        draw_pizza(
            screen,
            pizza_center,
            pizza_radius,
            pepperonis,
            basil_items,
            tomato_items,
        )

        pg.display.flip()
        clock.tick(60)

    pg.quit()


if __name__ == "__main__":
    main()