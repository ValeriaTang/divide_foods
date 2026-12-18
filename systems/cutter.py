# マウスの押下・移動・離上を取得
import math
import pygame as pg

from config import BACKGROUND, DISP_H, DISP_W, PIZZA_CENTER, PIZZA_RADIUS
from objects.pizza import draw_pizza
from objects.toppings import generate_toppings


def deform_cut_line(p1, p2):
    return [p1, p2]


def judge_cut(points):
    if len(points) < 2:
        return "Too short!"
    (x1, y1), (x2, y2) = points[0], points[-1]
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist < PIZZA_RADIUS * 1.2:
        return "Cheese not cut enough! (Too short)"
    return "Cut! (Add your unfair judgment here)"


def main():
    pg.init()
    pg.display.set_caption("Divide Foods")
    screen = pg.display.set_mode((DISP_W, DISP_H))
    clock = pg.time.Clock()
    font = pg.font.Font(None, 28)

    pepperonis, basil_items, tomato_items = generate_toppings(PIZZA_RADIUS)

    # ドラッグ・切断の状態管理
    dragging = False
    start_pos = None
    current_pos = None
    cut_line = None  # 確定した線 ((x1, y1), (x2, y2))
    status_text = "Drag across the pizza to cut! (R: Reset)"

    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                dragging = True
                start_pos = event.pos
                current_pos = event.pos
                cut_line = None
                status_text = "Cutting..."

            elif event.type == pg.MOUSEMOTION and dragging:
                current_pos = event.pos

            elif event.type == pg.MOUSEBUTTONUP and event.button == 1 and dragging:
                dragging = False
                current_pos = event.pos
                cut_line = deform_cut_line(start_pos, current_pos)
                status_text = judge_cut(cut_line)

            elif event.type == pg.KEYDOWN and event.key == pg.K_r:
                dragging = False
                start_pos = None
                current_pos = None
                cut_line = None
                pepperonis, basil_items, tomato_items = generate_toppings(PIZZA_RADIUS)
                status_text = "Drag across the pizza to cut! (R: Reset)"

        # --- 描画 ---
        screen.fill(BACKGROUND)
        draw_pizza(
            screen,
            PIZZA_CENTER,
            PIZZA_RADIUS,
            pepperonis,
            basil_items,
            tomato_items,
        )

        # ドラッグ中の線（プレビュー）
        if dragging and start_pos and current_pos:
            preview_pts = deform_cut_line(start_pos, current_pos)
            pg.draw.lines(screen, (255, 255, 255), False, preview_pts, 4)

        # 確定した線
        if cut_line:
            pg.draw.lines(screen, (255, 80, 80), False, cut_line, 5)

        # ステータスメッセージ
        text_surf = font.render(status_text, True, (40, 40, 40))
        screen.blit(text_surf, (20, 20))

        pg.display.flip()
        clock.tick(60)

    pg.quit()


if __name__ == "__main__":
    main()
