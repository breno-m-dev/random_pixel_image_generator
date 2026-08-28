

import random_pixel_image_generator
from random_pixel_image_generator import Color

WIDTH = 300
HEIGHT = 255

def main():
    """
    This code utilizes the class txt_analyser to read a .txt file and to
    Display every word present in the file, in order of occurrence. From
    The most used word to the least used word.
    """
    image_gen = random_pixel_image_generator.ImageGenerator(
        WIDTH, HEIGHT
    )
    #image_gen.liney_image()
    #image_gen.complete_random()
    #my_color = Color()
    #my_color.diferent_random_color(my_color.get_color_tuple())
  
   # for i in my
    background = Color(200,50,70,200)
    background.random_color()
    image_gen.walk_image(100, background )
    image_gen.save_image("aoba6")
    # for i in range(50):
    #     print(image_gen.generate_step())
    # print(image_gen.is_coord_limit((0,0)))
    # print(image_gen.is_coord_limit((WIDTH,0)) )
    # print(image_gen.is_coord_limit((0,HEIGHT)) )
    # print(image_gen.is_coord_limit((WIDTH,HEIGHT)) )
    # print(image_gen.is_coord_limit((123,1)) )
    
if __name__ == "__main__":
    main()