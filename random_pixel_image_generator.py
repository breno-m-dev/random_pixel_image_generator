#python -m venv .venv
#.venv\Scripts\Activate.ps1
#python -m pip install pillow

from PIL import Image
import random

WIDTH = 1920
HEIGHT = 1080

image = Image.new("RGBA", (WIDTH, HEIGHT), (255, 255, 255, 255))


for w in range(WIDTH):
    for h in range(HEIGHT):
        pass
        image.putpixel(
            (w, h),
            (
                random.randrange(0, 255, 1),
                random.randrange(0, 255, 1),
                random.randrange(0, 255, 1),
                random.randrange(0, 255, 1)
            )
        )

print(image.format, image.size, image.mode)


image.save("output.png")

# image.putpixel((15, 20), (255, 0, 0, 255))
# image.show()