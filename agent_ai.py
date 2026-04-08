import random

class AIAgent:

    def __init__(self):
        self.actions = ["UP", "DOWN", "LEFT", "RIGHT"]

    def choose_action(self, state):
        # random action (basic AI)
        action = random.choice(self.actions)
        return action
