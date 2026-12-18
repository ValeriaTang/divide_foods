import math
import random
import pygame as pg

from config import (
    BASIL,
    BASIL_DARK,
    BASIL_VEIN,
    PEPPERONI,
    PEPPERONI_DARK,
    PEPPERONI_FAT,
    TOMATO,
    TOMATO_CORE,
    TOMATO_DARK,
    TOMATO_SEED,
)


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
