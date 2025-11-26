#import the installed imageio package - python lib that reads and writes wide range of image data
import imageio.v3 as iio

#two lists, the image files location and the empty list to store extracted image data
imagefiles = ['ochi-1.jpg', 'ochi-2.jpg', 'ochi-3.jpg', 'ochi-4.jpg', 'ochi-5.jpg', 'ochi-6.jpg']
images = [ ]

#iterates the first list, extracts data and place them in the empty list
for imagefile in imagefiles:
    image_data = iio.imread(imagefile)
    images.append(image_data)

# creates gif from using the .imwrite method
iio.imwrite('ochi2.gif', images, duration = 500, loop = 0)
print("GIF created successfully!")
  