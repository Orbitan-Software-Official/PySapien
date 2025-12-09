import time
import math
import board
import busio
import adafruit_vl53l0x
import adafruit_ssd1306
from PIL import Image, ImageDraw

# --- I2C Setup ---
i2c = busio.I2C(board.SCL, board.SDA)

# --- VL53L0X Setup ---
tof = adafruit_vl53l0x.VL53L0X(i2c)

# --- OLED Setup ---
oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c)
oled.fill(0)
oled.show()

# --- Drawing Setup ---
image = Image.new("1", (oled.width, oled.height))
draw = ImageDraw.Draw(image)

cx, cy = oled.width // 2, oled.height - 1

servo("tilt", 50, 20, duration=0.3, interpolation="linear")
# --- I2C Setup ---

# --- Drawing Setup ---
image = Image.new("1", (oled.width, oled.height))
draw = ImageDraw.Draw(image)

cx, cy = oled.width // 2, oled.height - 1

# Sweep settings
min_angle = 0
max_angle = 180
sweep_time = 5.2  # seconds per sweep
direction = 1  # 1 = right, -1 = left

angle = min_angle
last_time = time.time()
doing_radarranger = True

while doing_radarranger == True:
    now = time.time()
    dt = now - last_time
    last_time = now

    # Move angle based on elapsed time
    total_range = max_angle - min_angle
    angle += direction * (total_range * dt / sweep_time)

    # Clamp angle and handle end-of-sweep
    if angle >= max_angle:
        angle = max_angle
        direction = -1
        # RIGHT END EVENT
        time.sleep(0.5)
        play(pingpong)
        servo("pan", 20, 90, duration=5, interpolation="linear")
        image = Image.new("1", (oled.width, oled.height))
        draw = ImageDraw.Draw(image)
    elif angle <= min_angle:
        time.sleep(0.5)
        play(pingpong)
        servo("pan", 90, 20, duration=5, interpolation="linear")
        angle = min_angle
        direction = 1
        # LEFT END EVENT
        image = Image.new("1", (oled.width, oled.height))
        draw = ImageDraw.Draw(image)
    # Get distance
    distance = tof.range

    # Radar line (smear)
    max_range = 2000
    tof.signal_rate_limit = 0.1
    tof.measurement_timing_budget = 33000
    r = min(distance, max_range) * (oled.height - 1) / max_range
    rad = math.radians(angle)
    x = int(cx + r * math.cos(rad))
    y = int(cy - r * math.sin(rad))
    draw.line((cx, cy, x, y), fill=255)

    # Draw base arcs
    for radius in range(20, oled.height, 20):
        draw.arc([cx - radius, cy - radius, cx + radius, cy + radius], 180, 360, fill=1)

    oled.image(image)
    oled.show()
    if pin6:
        doing_radarranger = False
