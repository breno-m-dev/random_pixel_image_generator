#python -m venv .venv
#.venv\Scripts\Activate.ps1
#python -m pip install pillow

from PIL import Image
import random

class Color:
    """
    Class color is used to make working with pixels easier. It has
    rgba attributes representing a pixel's attributes, and some methods
    to make the image generation easier.
    """
    test = 1
    def __init__(self, r = 255, g = 255, b = 255, a = 255):
        self.r = r
        self.g = g
        self.b = b
        self.a = a

    def random_color(self):
        """
        Changes the rgba attributes of the instance to a random color
        with random alpha channel aswell
        """
        self.r = random.randrange(0, 256, 1)
        self.g = random.randrange(0, 256, 1)
        self.b = random.randrange(0, 256, 1)
        self.a = random.randrange(0, 256, 1)

    def diferent_random_color(self, color: tuple[int, int, int, int]):
        """
        Changes the rgba attributes of the instance to a random color
        different from the color received as argument.
        Args:
            color (tuple()): Color that won't be generated
        """
        check_color = False
        # generates a color diferent from the background color
        while(check_color == False):
            new_color = Color.get_random_color_tuple()
            if new_color != color:
                check_color = True

        self.r, self.g, self.b, self.a = new_color
    
    def set_colors(self, color: tuple[int, int, int, int]):
        """
        Changes the rgba attributes of the instance to the specified
        rgba values received.
        Args:
            color (tuple()): Color that will be set on the instance
        """
        #remember to create a try catch here to test if color 
        # numbers are valid
        self.r = color[0]
        self.g = color[1]
        self.b = color[2]
        self.a = color[3]

    def get_color_tuple(self):
        """
        Returns:
            tuple(r,g,b,a): The current color of the instance
        """
        return (self.r, self.g , self.b, self.a)


    @staticmethod
    def get_random_color_tuple():
        """
        Static method that returns a random color.
        Returns:
            tuple(r,g,b,a): Random color, independent of the instance
        """ 
        r = random.randrange(0, 256, 1)
        g = random.randrange(0, 256, 1)
        b = random.randrange(0, 256, 1)
        a = random.randrange(0, 256, 1)
        return (r, g, b, a)


    
class ImageGenerator:
    """
    Class that generates random images among certain patterns. It uses
    the class Color to aid the image generation. It also uses the class
    Image from the library pillow (PIL) to create and access image 
    files.
    """
    def __init__(self, width, height):
        self.width = width
        self.height = height 
        self.image = Image.new(
            "RGBA",
            (width, height),
            (255, 255, 255, 255)
        )

    def is_coord_valid(self, coord: tuple[int, int]) -> bool:
        """
        Checks if a coordinate is inside the limits of the image
        Args: 
            coord(tuple[int,int]): coordinate checked
        Returns:
            (Bool): True if the coordinate inside the limits

        """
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
        """
        Checks if a coordinate is at the edge of the image.
        Args:
            coord(tuple[int,int]): coordinate checked
        Returns:
            (Bool): True if the coordinate inside at the limits.
        """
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
        """
        Generates a random number among the list [-1, 1, 0]
        This is used to generate the next coordinate to fill an image
        in generations like the walk generation.
        Returns:
            int: random integer among [-1, 1, 0]
        """
        return random.choice([-1,1,0])

    def complete_random(self):
        """
        Generate a random image for the current instance, The image is a
        complete random image, all pixels are 100% random. This is a 
        pure noise image.
        
        """
        for w in range(self.width):
            for h in range(self.height):
                
                self.image.putpixel(
                    (w, h),
                    (
                        Color.get_random_color_tuple()
                    )
                )

    def fill_background(self, color:Color):
        """
        Fills all the pixels of the image of the instance with the color
        sent through the argument. This is useful to generate an image
        over a colored canvas. Only useful as canvas for generations
        that don't fill all the pixels.
        Args:
            color(Color): color used to fill up the image.
        """
        for w in range(self.width):
            for h in range(self.height):
                self.image.putpixel(
                    (w, h),
                    color.get_color_tuple()
                    
                )

    def liney_image(self):
        """
        Generate a random image for the current instance, The image is a
        complete follows a pattern that has a higher chance of
        generating horizontal pixel lines with 1 pixel of height.
        It looks less noisy than the 100% random one.
        
        """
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

    def walk_image(self, num_walks: int, background: Color):
        """
        Generate a random image for the current instance, The image is a
        complete follows a pattern that starts from a single point, and
        "walks" randomly until it finds an edge of the image. Each
        repetition of this generation is called a walk. The image is
        generated over a colored canvas. The images of this generation
        usually look like geographical maps.
        Args:
            num_walks(int): Number of walk generations over the canvas
            background(Color): Color of the canvas.
        
        """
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
        """
        Saves the image as an png image.
        Args:
            filename(str): File name, without the need of adding .png
        """
        self.image.save(filename + ".png")



# image.putpixel((15, 20), (255, 0, 0, 255))
# image.show()