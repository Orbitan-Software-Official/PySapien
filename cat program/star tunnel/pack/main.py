import time
import random
WIDTH = 128
HEIGHT = 64
NUM_STARS = 80
MAX_DEPTH = 16
class Star:
    def __init__(self):
        self.reset()
    def reset(self):
        self.x = random.uniform(-1, 1)
        self.y = random.uniform(-1, 1)
        self.z = random.uniform(1, MAX_DEPTH)
    def update(self):
        self.z -= 0.3
        if self.z <= 0.3:
            self.reset()
    def project(self):
        factor = WIDTH / (2 * self.z)
        sx = int(self.x * factor + WIDTH / 2)
        sy = int(self.y * factor + HEIGHT / 2)
        size = max(1, int((1 - self.z / MAX_DEPTH) * 2.5))
        return sx, sy, size
stars = [Star() for _ in range(NUM_STARS)]
pin6 = False
while not pin6:
    start_frame = time.monotonic()
    oled.fill(0)
    for star in stars:
        star.update()
        sx, sy, size = star.project()
        if 0 <= sx < WIDTH and 0 <= sy < HEIGHT:
            for dx in range(size):
                for dy in range(size):
                    px = sx + dx
                    py = sy + dy
                    if 0 <= px < WIDTH and 0 <= py < HEIGHT:
                        oled.pixel(px, py, 1)
    oled.show()
    elapsed = time.monotonic() - start_frame
    delay = max(0, 0.016 - elapsed)
    time.sleep(delay)
