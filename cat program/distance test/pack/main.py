
import adafruit_vl53l0x

from PIL import Image, ImageDraw, ImageFont


# --- Sensor Setup ---
# Use VL53L0X
tof = adafruit_vl53l0x.VL53L0X(i2c)


image = Image.new("1", (oled.width, oled.height))
draw = ImageDraw.Draw(image)

while True:
    distance = tof.range  
    
    draw.rectangle((0, 0, 128, 64), outline=0, fill=0)
    draw.text((0, 0), "VL53L0X Sensor", font=font, fill=255)
    draw.text((0, 20), f"Dist: {distance} mm", font=font, fill=255)
    draw.text((0, 40), f"{distance/10:.1f} cm", font=font, fill=255)

    oled.image(image)
    oled.show()
    time.sleep(0.1)
