"""
problem 3: bw image transition
"""
from fileinput import filename

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import sys

def image_load(filename): #load image file and return as numpy array
    return plt.imread(filename)

#part a)
def convert_bw(img):
    '''converts a image ndarray with shape (height,width,3) 
    and dtype np.uint8 and returns the B/W (actually, grayscale) version of that image,'''
    bw = np.empty(img.shape, dtype=np.uint8) #create empty array with same shape as img and dtype uint8
    gray = np.mean(img, axis=2) #mean of the 3 color channels to get grayscale value
    gray_3d = gray[:, :, np.newaxis] #add a new axis to make it 3D again using np.newaxis

    bw[:] = gray_3d #broadcast the grayscale values to all 3 channels
    return bw

#part b)
def image_gen(filename, steps=30):
    """Generator for image arrays. color to grayscale and back to color"""
    img1 = image_load(filename) # load the first image
    img2 = convert_bw(img1) # convert the first image to grayscale

    # go from img1 to img2 than back to img1. s varies from 0 to 1 and then back to 0:
    svalues = np.hstack([np.linspace(0.0, 1.0, steps), np.linspace(1.0, 0, steps)])

    # construct now the list of images, so that we don't have to repeat that later:
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]

    # get a new image as a combination of img1 and img2
    while True: # repeat all images in a loop
        for img in images:
            yield img

#part c)
fig = plt.figure()
# create image plot and indicate this is animated. Start with an image.
im = plt.imshow(image_load("florida-keys-800-480.jpg"), interpolation='none') #removed animation=True because it is not a valid argument for imshow. 
# the two images must have the same shape:
imggen = image_gen("florida-keys-800-480.jpg", steps=30)
# updatefig is called for each frame, each update interval:
def updatefig(*args):
    global imggen
    img_array = next(imggen) # get next image animation frame
    im.set_array(img_array) # set it. FuncAnimation will display it
    return (im,)

# create animation object that will call function updatefig every 60 ms
ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False)
plt.title("Image transformation")
plt.show()