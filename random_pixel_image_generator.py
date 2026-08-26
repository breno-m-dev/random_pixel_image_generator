#python -m venv .venv
#.venv\Scripts\Activate.ps1
#python -m pip install pillow

from PIL import Image
import random
class Color:
    test = 1
    def __init__(self):
        self.r = 0
        self.g = 0
        self.b = 0
        self.a = 0
        pass
    
    def random_color():
        r = random.randrange(0, 256, 1),
        g = random.randrange(0, 256, 1),
        b = random.randrange(0, 256, 1),
        a = random.randrange(0, 256, 1)

    def set_colors(self, color: tuple[int, int, int, int]):
        #do a try catch here to test if color numbers are valid
        self.r = color[0]
        self.g = color[1]
        self.b = color[2]
        self.a = color[3]

    def get_color_tuple(self):
        return (self.r, self.g , self.b, self.a)
    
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
                    if(random.randrange(1,101) <= 99) and (w != 0):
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
    def fill_background(self, r, g, b, a):
        for w in range(self.width):
            for h in range(self.height):
                self.image.putpixel(
                    (w, h),
                    (
                        r,
                        g,
                        b,
                        a
                    )
                )
    def walk_image(self, walks: int, background):
        walk_count = 0
        self.fill_background(
            r = background[0],
            g = background[1],
            b = background[2],
            a = background[3])
            
        # while( walk_count < walks):
        #     coord_check = False
        #     while(not coord_check):
        #         start_coord = (
        #             random.randrange(0, self.width - 1), 
        #             random.randrange(0, self.height - 1)
        #         )
        #         #if image.getpixel()

           


    def save_image(self, filename:str):
        self.image.save(filename + ".png")



# image.putpixel((15, 20), (255, 0, 0, 255))
# image.show()