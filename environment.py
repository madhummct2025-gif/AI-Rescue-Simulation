import random

class Environment:
    def __init__(self, size=10):
        self.size = size
        self.reset()

    # RESET ENVIRONMENT
    def reset(self):
        self.agent_pos = [0, 0]
        self.victims = []

        for _ in range(5):
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
            self.victims.append([x, y])

        return self.get_state()

    # CURRENT STATE
    def get_state(self):
        return {
            "agent": self.agent_pos,
            "victims": self.victims
        }

    # STEP FUNCTION (CORE OF AI ENV)
    def step(self, action):

        reward = -1   # small penalty each move
        done = False

        x, y = self.agent_pos

        if action == "UP":
            y -= 1
        elif action == "DOWN":
            y += 1
        elif action == "LEFT":
            x -= 1
        elif action == "RIGHT":
            x += 1

        # keep inside grid
        x = max(0, min(self.size - 1, x))
        y = max(0, min(self.size - 1, y))

        self.agent_pos = [x, y]

        # COLLISION CHECK
        for victim in self.victims[:]:
            if victim == self.agent_pos:
                self.victims.remove(victim)
                reward += 10
                print("✅ Victim rescued! Reward +10")

        # FINISH CONDITION
        if len(self.victims) == 0:
            done = True
            print("🎉 All victims rescued!")

        return self.get_state(), reward, done
