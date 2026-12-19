#!/usr/bin/env python3

from PIL import Image, ImageOps
import numpy

def fold(img):
    rating = []
    factor = []

    for i in range(10):
        a = i+1

        o_width = img.size[0]
        o_height = img.size[1]

        
        work_img = img.resize((round(o_width/a),round(o_height/a)), Image.Resampling.LANCZOS)

        w_width =  work_img.size[0]
        w_height = work_img.size[1]

        rating.append((abs(100-w_width) + abs(100-w_height)) / 2)
        factor.append(a)

    ratio = rating.index(min(rating))
    ratio += 1

    final_img = img.resize((round(o_width/ratio),round(o_height/ratio)), Image.Resampling.LANCZOS)
    return final_img

density = ["Ñ","@","#","W",
           "$","9","8","7",
           "6","5","4","3",
           "2","1","0","?",
           "!","a","b","c",
           ";",":","+","=",
           "-",",",".","_"," "]

try:
    img = Image.open(input("Image to be Processed: "))
except FileNotFoundError:
     print("File Not Found")
output = open("output.txt","w+")

img = fold(img)
img = ImageOps.grayscale(img)

size = img.size
width = size[0]
height = size[1]

x = 0
y = 0

for i in range(width*height):
    if x > width-1:
        output.write("\n")
        y += 1
        x = 0
        
    brightness = img.getpixel((x,y))

    #pixelBrightness = sum([R,G,B])/3
    pixelChar = round(numpy.interp(brightness,[0,255],[0,27]))

    if pixelChar > 27:
        pixelChar = 28

    output.write(density[pixelChar])
    output.write(density[pixelChar])
    x += 1

#path = os.path.join("/Users/richardoleary/Projects/Python/ascii/compressed.png")
#os.remove(path)
