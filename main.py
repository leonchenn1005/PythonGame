# main.py
import pygame
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS,
    BG_COLOR, GRID_COLOR, ORIGIN_COLOR, TEXT_COLOR, TILE_SIZE
)
from src.player import Player


def draw_infinite_grid(surface, camera_offset):
    # Use modulo (%) to calculate the grid starting offset for an infinitely scrolling floor
    start_x = -(camera_offset.x % TILE_SIZE)
    start_y = -(camera_offset.y % TILE_SIZE)

    x = start_x
    while x < SCREEN_WIDTH:
        pygame.draw.line(surface, GRID_COLOR, (x, 0), (x, SCREEN_HEIGHT))
        x += TILE_SIZE

    y = start_y
    while y < SCREEN_HEIGHT:
        pygame.draw.line(surface, GRID_COLOR, (0, y), (SCREEN_WIDTH, y))
        y += TILE_SIZE

    # Draw a red cross marker at the world origin (0, 0) as a movement reference
    origin = pygame.math.Vector2(0, 0) - camera_offset
    pygame.draw.line(surface, ORIGIN_COLOR, (origin.x - 15, origin.y), (origin.x + 15, origin.y), 2)
    pygame.draw.line(surface, ORIGIN_COLOR, (origin.x, origin.y - 15), (origin.x, origin.y + 15), 2)


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pendulum of the End")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 28)

    player = Player(0, 0)
    screen_center = pygame.math.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    running = True
    while running:
        # Calculate elapsed time per frame in seconds (dt) and cap at 60 FPS
        dt = clock.tick(FPS) / 1000.0

        # 1. Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # 2. Update game state
        player.update(dt)
        camera_offset = player.pos - screen_center

        # 3. Render screen
        screen.fill(BG_COLOR)
        draw_infinite_grid(screen, camera_offset)
        player.draw(screen, camera_offset)

        # Display world coordinates and real-time FPS in the top-left corner
        hud_text = f"Pos: ({int(player.pos.x)}, {int(player.pos.y)})  |  FPS: {int(clock.get_fps())}"
        hud_surface = font.render(hud_text, True, TEXT_COLOR)
        screen.blit(hud_surface, (15, 15))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()