import pygame as pg

DISP_W, DISP_H = 900, 650

BACKGROUND = (238, 232, 220)
CRUST = (177, 104, 48)
CRUST_LIGHT = (218, 153, 83)
CHEESE = (245, 184, 75)
CHEESE_LIGHT = (255, 211, 115)
PEPPERONI = (190, 58, 43)
PEPPERONI_DARK = (139, 39, 32)
BASIL = (74, 133, 75)
WHITE = (255, 239, 195)
PLATE = (255, 255, 255)

def draw_pizza(surface, center, radius):
    x, y = center
    pg.draw.circle(surface, (220, 211, 194), (x + 20, y + 25), radius + 20)

    pg.draw.circle(surface, PLATE, center, radius + 20)

    # 1. ピザの影
    pg.draw.circle(surface, (220, 211, 194), (x + 5, y + 8), radius + 5)

    # 2. ピザの耳
    pg.draw.circle(surface, CRUST, center, radius)

    # 耳の内側の色
    pg.draw.circle(surface, CRUST_LIGHT, center, radius - 10)

    # 3. チーズ
    pg.draw.circle(surface, CHEESE, center, radius - 22)

    # 4. チーズのハイライト
    pg.draw.circle(surface, CHEESE_LIGHT, center, radius // 2)

    # 5. サラミ
    pepperonis = [
        (-65, -55),
        (35, -75),
        (75, -10),
        (-30, 25),
        (45, 65),
        (-85, 65),
        (0, 85),
    ]

    for px, py in pepperonis:
        pos = (x + px, y + py)
        pg.draw.circle(surface, PEPPERONI_DARK, pos, 23)
        pg.draw.circle(surface, PEPPERONI, pos, 20)

        # サラミの小さな模様
        pg.draw.circle(surface, (220, 100, 75), (pos[0] - 6, pos[1] - 5), 3)

    # 6. バジル
    basil_positions = [
        (-110, -5),
        (100, -85),
        (-5, -115),
        (105, 100),
        (-105, 105),
    ]

    for bx, by in basil_positions:
        pos = (x + bx, y + by)
        pg.draw.ellipse(surface, BASIL, (pos[0] - 9, pos[1] - 15, 18, 30))
        pg.draw.line(
            surface,
            (180, 205, 125),
            (pos[0], pos[1] - 10),
            (pos[0], pos[1] + 10),
            2,
        )


def main():
    pg.init()
    pg.display.set_caption("Divide Foods")
    screen = pg.display.set_mode((DISP_W, DISP_H))
    clock = pg.time.Clock()

    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

        screen.fill(BACKGROUND)
        draw_pizza(screen, (DISP_W // 2, DISP_H // 2), 210)

        pg.display.flip()
        clock.tick(60)

    pg.quit()


if __name__ == "__main__":
    main()