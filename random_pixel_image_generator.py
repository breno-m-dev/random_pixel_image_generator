#python -m venv .venv
#.venv\Scripts\Activate.ps1
#python -m pip install pillow

from PIL import Image
import random



class ImageGenerator:
    def __init__(self, width, height):
        self.width = width
        self.height = height 
        self.image = Image.new(
            "RGBA",
            (width, height),
            (255, 255, 255, 255)
        )

    def complete_random(self):
        for w in range(self.width):
            for h in range(self.height):
                
                self.image.putpixel(
                    (w, h),
                    (
                        random.randrange(0, 255, 1),
                        random.randrange(0, 255, 1),
                        random.randrange(0, 255, 1),
                        random.randrange(0, 255, 1)
                    )
                )
    def liney_image(self):
            for w in range(self.width):
                for h in range(self.height):
                    if(random.randrange(1,101) <= 95) and (w != 0):
                        self.image.putpixel(
                            (w, h),
                            self.image.getpixel((w - 1, h))   
                        )
                    else:                    
                        self.image.putpixel(
                            (w, h),
                            (
                                random.randrange(0, 255, 1),
                                random.randrange(0, 255, 1),
                                random.randrange(0, 255, 1),
                                random.randrange(0, 255, 1)
                            )
                        )


    def save_image(self, filename:str):
        self.image.save(filename + ".png")



# image.putpixel((15, 20), (255, 0, 0, 255))
# image.show()