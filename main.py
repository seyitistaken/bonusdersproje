"""Zip puzzle: pygame interface. All puzzle rules live in logic.py."""
import pygame

from levels import LEVELS
from logic import can_move, is_solved

WIDTH, HEIGHT = 640, 720
BOARD = 576
LEFT, TOP = (WIDTH - BOARD) // 2, 96

BG = (23, 30, 48)
CELL = (39, 50, 77)
GRID = (68, 82, 120)
PATH = (255, 171, 64)
VISITED = (84, 71, 72)
WHITE = (245, 247, 252)
DARK = (20, 24, 36)
GREEN = (92, 214, 140)


class Game:
    def __init__(self):
        self.load(0)

    def load(self, index):
        self.index = index
        self.level = LEVELS[index]
        self.size = self.level["size"]
        self.cell = BOARD // self.size
        self.path = []
        self.solved_at = None
        self.finished = False

    def center(self, cell):
        row, col = cell
        return (LEFT + col * self.cell + self.cell // 2,
                TOP + row * self.cell + self.cell // 2)

    def cell_at(self, pos, margin=0.0):
        """Cell under the mouse. margin ignores cell edges while dragging."""
        x, y = pos[0] - LEFT, pos[1] - TOP
        col, row = x // self.cell, y // self.cell
        if not (0 <= row < self.size and 0 <= col < self.size):
            return None
        edge = margin * self.cell
        if not (edge <= x % self.cell <= self.cell - edge
                and edge <= y % self.cell <= self.cell - edge):
            return None
        return (row, col)

    def visit(self, cell):
        if cell is None or self.solved_at is not None:
            return
        if len(self.path) >= 2 and cell == self.path[-2]:
            self.path.pop()                      # moving back = undo
        elif can_move(self.path, cell, self.level):
            self.path.append(cell)
            if is_solved(self.path, self.level):
                self.solved_at = pygame.time.get_ticks()

    def drag(self, pos, rel):
        """Sample along the mouse movement so fast drags skip no cells."""
        steps = max(1, max(abs(rel[0]), abs(rel[1])) // 6)
        for i in range(1, steps + 1):
            back = 1 - i / steps
            point = (int(pos[0] - rel[0] * back), int(pos[1] - rel[1] * back))
            self.visit(self.cell_at(point, margin=0.12))

    def hint(self):
        """Keep the correct start of the path and add one correct step."""
        if self.solved_at is not None:
            return
        solution = self.level["solution"]
        good = 0
        while good < len(self.path) and self.path[good] == solution[good]:
            good += 1
        self.path = self.path[:good]
        self.visit(solution[good])

    def key(self, key):
        if key == pygame.K_r:
            self.load(0 if self.finished else self.index)
        elif key == pygame.K_BACKSPACE and self.solved_at is None:
            del self.path[-1:]
        elif key == pygame.K_h:
            self.hint()
        elif key == pygame.K_RIGHT:
            self.load((self.index + 1) % len(LEVELS))
        elif key == pygame.K_LEFT:
            self.load((self.index - 1) % len(LEVELS))

    def update(self):
        """A short pause on "Solved!", then the next level."""
        if self.solved_at is None or self.finished:
            return
        if pygame.time.get_ticks() - self.solved_at > 1500:
            if self.index + 1 < len(LEVELS):
                self.load(self.index + 1)
            else:
                self.finished = True

    def message(self):
        if self.finished:
            return "All levels complete! Press R to play again"
        if self.solved_at is not None:
            return "Solved!"
        if len(self.path) == self.size * self.size:
            return "Board full, but the path must end on the last number"
        if not self.path:
            return "Start at 1"
        return "R: restart   Backspace: undo   H: hint"

    def draw(self, screen, big, small):
        screen.fill(BG)
        title = big.render(f"Level {self.index + 1} / {len(LEVELS)}", True, WHITE)
        screen.blit(title, (LEFT, 34))
        count = small.render(f"{len(self.path)} / {self.size ** 2} cells", True, WHITE)
        screen.blit(count, count.get_rect(topright=(LEFT + BOARD, 44)))

        solved = self.solved_at is not None
        for row in range(self.size):
            for col in range(self.size):
                rect = pygame.Rect(LEFT + col * self.cell, TOP + row * self.cell,
                                   self.cell, self.cell)
                fill = VISITED if (row, col) in self.path else CELL
                pygame.draw.rect(screen, fill, rect)
                pygame.draw.rect(screen, GRID, rect, 1)

        color = GREEN if solved else PATH
        width = self.cell // 3
        points = [self.center(c) for c in self.path]
        for a, b in zip(points, points[1:]):
            pygame.draw.line(screen, color, a, b, width)
        for point in points:
            pygame.draw.circle(screen, color, point, width // 2)
        if points:
            pygame.draw.circle(screen, color, points[-1], int(self.cell * 0.28))

        number_font = pygame.font.Font(None, int(self.cell * 0.55))
        for cell, number in self.level["numbers"].items():
            center = self.center(cell)
            pygame.draw.circle(screen, WHITE, center, int(self.cell * 0.3))
            pygame.draw.circle(screen, color if cell in self.path else GRID,
                               center, int(self.cell * 0.3), 4)
            text = number_font.render(str(number), True, DARK)
            screen.blit(text, text.get_rect(center=center))

        status = (big if solved else small).render(
            self.message(), True, GREEN if solved else WHITE)
        screen.blit(status, status.get_rect(center=(WIDTH // 2, HEIGHT - 24)))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Zip Puzzle")
    big = pygame.font.Font(None, 48)
    small = pygame.font.Font(None, 28)
    clock = pygame.time.Clock()
    game = Game()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                game.key(event.key)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                game.visit(game.cell_at(event.pos))
            elif event.type == pygame.MOUSEMOTION and event.buttons[0]:
                game.drag(event.pos, event.rel)
        game.update()
        game.draw(screen, big, small)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
