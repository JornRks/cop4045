#problem 4
#import numpy as np and image_blur functions
import numpy as np
from image_blur import image_load, image_save, img_blur

#part a)
def img_miniature(img, blur_levels):
    ''' returns a new image ndarray of the same shape as img with the miniature effect applied, but with minimum three slices 
        of different blurring levels.'''
    
    height, width, channels = img.shape #get the shape of the image
    slices = len(blur_levels) #get the number of slices to create
    slice_height = height // slices #calculate the height of each slice

    output_img = np.empty((height, width, channels), dtype=np.uint8) #create an empty array to hold the output image
    
    for i in range(slices): #loop through the slices
        start = i * slice_height #calculate the start row of the slice
        end = (i + 1) * slice_height #calculate the end row of the slice

        size = blur_levels[i] #get the blur level for the current slice
        weight = np.ones((size, size))
        blurred_img = img_blur(img, weight) #blur the image using the current blur level

        output_img[start:end] = blurred_img[start:end] #assign the blurred slice to the output image
    return output_img
#part b)

def main():
    blur_levels = [31, 21, 9, 1, 7] #list of blur levels to use 
    img = image_load("nyc-blur-image.jpg") #load the image

    output_img = img_miniature(img, blur_levels) #apply the miniature effect to the image
    image_save("nyc-blur-output.jpg", output_img) #save the output image


if __name__ == "__main__":
    main()
