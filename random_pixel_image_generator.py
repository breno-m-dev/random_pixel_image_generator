#python -m venv .venv
#.venv\Scripts\Activate.ps1
#python -m pip install pillow

from PIL import Image
import random
class Color:
    test = 1
    def __init__(self, r = 255, g = 255, b = 255, a = 255):
        self.r = r
        self.g = g
        self.b = b
        self.a = a

    
    def random_color(self):
        self.r = random.randrange(0, 256, 1)
        self.g = random.randrange(0, 256, 1)
        self.b = random.randrange(0, 256, 1)
        self.a = random.randrange(0, 256, 1)
    def diferent_random_color(self, color: tuple[int, int, int]):
        check_color = False
        # generates a color diferent from the background color
        while(check_color == False):
            new_color = Color.get_random_color_tuple()
            if new_color != color:
                check_color = True

        self.r, self.g, self.b, self.a = new_color
    
    def set_colors(self, color: tuple[int, int, int, int]):
        #remember to create a try catch here to test if color 
        # numbers are valid
        self.r = color[0]
        self.g = color[1]
        self.b = color[2]
        self.a = color[3]

    def get_color_tuple(self):
        return (self.r, self.g , self.b, self.a)
    def get_random_color_tuple():
        r = random.randrange(0, 256, 1)
        g = random.randrange(0, 256, 1)
        b = random.randrange(0, 256, 1)
        a = random.randrange(0, 256, 1)
        return (r, g, b, a)


    
class ImageGenerator:
    def __init__(self, width, height):
        self.width = width
        self.height = height 
        self.image = Image.new(
            "RGBA",
            (width, height),
            (255, 255, 255, 255)
        )

    def is_coord_valid(self, coord: tuple[int, int]) -> bool:
        if (
            coord[0] < 0 
            or coord[0] >= self.width
            or coord [1] < 0
            or coord [1] >= self.height
        ):
            return False
        else:
            return True
    def is_coord_limit(self, coord: tuple[int, int]) -> bool:
        if (
            coord[0] == 0
            or coord[1] == 0
            or coord[0] == self.width -1
            or coord[1] == self.height -1
                  
        ):
            return True
        else:
            return False
    def new_step(self):
        return random.choice([-1,1,0])

    def complete_random(self):
        for w in range(self.width):
            for h in range(self.height):
                
                self.image.putpixel(
                    (w, h),
                    (
                        Color.get_random_color_tuple()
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
                                Color.get_random_color_tuple()
                            )
                        )
    def fill_background(self, color:Color):
        for w in range(self.width):
            for h in range(self.height):
                self.image.putpixel(
                    (w, h),
                    color.get_color_tuple()
                    
                )

    
       
    def walk_image(self, num_walks: int, background: Color):
        walk_count = 0
        self.fill_background(background)
        while(walk_count < num_walks):
            walk_color = Color()
            walk_color.diferent_random_color(background.get_color_tuple())
            walk_end = False

            (w,h) = (
                    random.randrange(0, self.width),
                    random.randrange(0, self.height)
                )
            while(walk_end == False):
                next_coord = (
                    self.new_step() + w,
                    self.new_step() + h)
                print("next coord: ")
                print(next_coord)
                if(self.is_coord_valid(next_coord)):
                    print(next_coord+walk_color.get_color_tuple())
                    print(" oioioi")
                    self.image.putpixel(
                        next_coord,
                        walk_color.get_color_tuple()
                    )
                    w,h = next_coord
                    print("w,h vvvvv")
                    print(w)
                    print(h)
                    print("wh^^")
                if (
                    self.is_coord_limit(next_coord)
                ):  
                    print("fim da linha")
                    walk_end = True

                    
            walk_count += 1
           


    def save_image(self, filename:str):
        self.image.save(filename + ".png")



# image.putpixel((15, 20), (255, 0, 0, 255))
# image.show()