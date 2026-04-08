import pygame

CELL_SIZE = 50

class Renderer:
    def __init__(self, env):
        pygame.init()
        self.env = env
        self.size = env.size * CELL_SIZE
        self.screen = pygame.display.set_mode((self.size, self.size))
        pygame.display.set_caption("OpenEnv Disaster Response")

    def draw(self):
        self.screen.fill((255, 255, 255))

        # draw victims (RED)
        for v in self.env.victims:
            pygame.draw.circle(
                self.screen,
                (255, 0, 0),
                (v[0]*CELL_SIZE+25, v[1]*CELL_SIZE+25),
                10
            )

        # draw agent (BLUE)
        pygame.draw.rect(
            self.screen,
            (0, 0, 255),
            (
                self.env.agent_pos[0]*CELL_SIZE,
                self.env.agent_pos[1]*CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )
        )

        pygame.display.update()
