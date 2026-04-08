class Agent:
    def __init__(self):
        # starting position
        self.x = 0
        self.y = 0

    def move(self, direction):
        if direction == "UP":
            self.y -= 1

        elif direction == "DOWN":
            self.y += 1

        elif direction == "LEFT":
            self.x -= 1

        elif direction == "RIGHT":
            self.x += 1
