import os
import pygame
import math

def load_image(path, alpha=255):
    img = pygame.image.load(path).convert()
    img.set_colorkey((0,0,0,0))
    img.set_alpha(alpha)
    return img

def load_images(path, numeric=False, alpha=255):
    imgs = []
    if numeric:
        sorted_paths = []
        for img in os.listdir(path):
            sorted_paths.append(img)
        
        sorted_paths.sort(key=lambda f: int(os.path.splitext(f)[0]))
        for img in sorted_paths:
            #print(img)
            imgs.append(load_image(os.path.abspath(os.path.join(path, img)), alpha))

    else:
        for img in os.listdir(path):
            imgs.append(load_image(os.path.abspath(os.path.join(path, img)), alpha))
        
    return imgs

def point_to_point_dist(point1, point2):
    """get the vector distance from one point to another"""

    if type(point1) not in (list, tuple): raise ValueError("Cannot do that.")
    if type(point2) not in (list, tuple): raise ValueError("Cannot do that.")

    if len(point1) != 2 or len(point2) != 2: raise ValueError("Cannot do that either.")

    return math.hypot(point1[0]-point2[0], point1[1]-point2[1]) #this is the magnitude of the created vector

print(point_to_point_dist([3,4], [1,2]))

class Animation:
    def __init__(self, images, img_dur=5, loop=True):
        self.images = images
        self.loop = loop
        self.img_duration = img_dur
        self.done = False
        self.frame = 0

    def copy(self):
        return Animation(self.images, self.img_duration, self.loop)
    
    def update(self):
        if self.loop:
            self.frame = (self.frame + 1) % (self.img_duration * len(self.images))
        else:
            self.frame = min(self.frame + 1, self.img_duration * len(self.images) - 1)
            if self.frame >= self.img_duration * len(self.images) - 1:
                self.done = True

    def img(self):
        return self.images[int(self.frame / self.img_duration)]

