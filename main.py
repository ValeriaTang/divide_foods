
import asyncio
import pygame as pg

from config import DISP_W, DISP_H, BACKGROUND
from objects.pizza import draw_pizza
from objects.toppings import generate_toppings


async def main():
    pg.init()
    pg.display.set_caption("Divide Foods")

    screen = pg.display.set_mode((DISP_W, DISP_H))
    clock = pg.time.Clock()

    pizza_center = (DISP_W // 2, DISP_H // 2)
    pizza_radius = 210

    pepperonis, basil_items, tomato_items = generate_toppings(
        pizza_radius
    )

    running = True

    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

            elif event.type == pg.KEYDOWN and event.key == pg.K_r:
                pepperonis, basil_items, tomato_items = generate_toppings(
                    pizza_radius
                )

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

        await asyncio.sleep(0)

    pg.quit()


if __name__ == "__main__":
    asyncio.run(main())
