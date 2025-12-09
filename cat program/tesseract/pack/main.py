import time
import math

WIDTH = 128
HEIGHT = 64

# Replace this with real GPIO input or flag
pin6 = False  # Set this to True externally to stop the loop

# Define vertices of a 4D tesseract (hypercube)
vertices = []
for i in range(16):
    x = -0.8 if i & 1 == 0 else 0.8
    y = -0.8 if i & 2 == 0 else 0.8
    z = -0.8 if i & 4 == 0 else 0.8
    w = -0.8 if i & 8 == 0 else 0.8
    vertices.append([x, y, z, w])

# Generate edge pairs
edges = []
for i in range(len(vertices)):
    for j in range(i + 1, len(vertices)):
        diff = sum([vertices[i][k] != vertices[j][k] for k in range(4)])
        if diff == 1:
            edges.append((i, j))

angle = 0

def rotate4d(v, a):
    x, y, z, w = v

    # Rotate X-W
    c = math.cos(a)
    s = math.sin(a)
    x, w = x * c - w * s, x * s + w * c

    # Rotate Z-W
    c = math.cos(a * 0.5)
    s = math.sin(a * 0.5)
    z, w = z * c - w * s, z * s + w * c

    # Rotate Y-Z
    c = math.cos(a)
    s = math.sin(a)
    y, z = y * c - z * s, y * s + z * c

    # Rotate X-Y
    c = math.cos(a * 0.5)
    s = math.sin(a * 0.5)
    x, y = x * c - y * s, x * s + y * c

    return [x, y, z, w]

def project(v):
    x, y, z, w = v
    factor4d = 1 / (2 - w)
    x *= factor4d
    y *= factor4d
    z *= factor4d

    factor3d = WIDTH / (5 + z)  # Slightly smaller projection
    px = int(x * factor3d + WIDTH / 2)
    py = int(y * factor3d + HEIGHT / 2)
    return px, py

# Main loop
while not pin6:
    oled.fill(0)

    # Rotate and project all vertices
    rotated = [rotate4d(v, angle) for v in vertices]
    projected = [project(v) for v in rotated]

    # Draw edges
    for i, j in edges:
        x0, y0 = projected[i]
        x1, y1 = projected[j]

        # Bresenham line algorithm
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            if 0 <= x0 < WIDTH and 0 <= y0 < HEIGHT:
                oled.pixel(x0, y0, 1)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    oled.show()
    angle += 0.04
    time.sleep(0.016)