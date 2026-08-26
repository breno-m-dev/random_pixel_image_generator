

import random_pixel_image_generator

WIDTH = 1920
HEIGHT = 1080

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
    image_gen.walk_image(1, (255,125,0,200) )
    image_gen.save_image("aoba")
    

if __name__ == "__main__":
    main()