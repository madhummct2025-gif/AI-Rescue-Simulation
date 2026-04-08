import pygame
from environment import Environment
from render import Renderer
from agent_ai import AIAgent

env = Environment()
renderer = Renderer(env)
agent = AIAgent()

running = True
clock = pygame.time.Clock()

state = env.reset()

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # AI chooses action automatically
    action = agent.choose_action(state)

    # environment updates
    state, reward, done = env.step(action)

    print("Action:", action, "Reward:", reward)

    renderer.draw()
    clock.tick(5)   # slower so you can see movement

    # restart episode when finished
    if done:
        print("🔁 Restarting Environment")
        state = env.reset()

pygame.quit()
