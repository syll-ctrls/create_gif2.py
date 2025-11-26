# This script is to check the image mode of ochi pics
#  before proceeding to convert the pics using pillow package

#imageio only accepts Grayscale (2 dimensions: width, height),
#  RGB (3 dimensions: width, height, 3 color channels), or RGBA (width, height, 4 color channels).

from PIL import Image

filenames =['ochi-1.jpg', 'ochi-2.jpg', 'ochi-3.jpg', 'ochi-4.jpg', 'ochi-5.jpg', 'ochi-6.jpg']

for filename in filenames:
    with Image.open(filename) as img:
        print(f"File:{filename}, Mode: {img.mode}")

#File:ochi-1.jpg, Mode: RGB

#ile:ochi-2.jpg, Mode: RGB
#ile:ochi-3.jpg, Mode: RGB
#ile:ochi-4.jpg, Mode: RGB
#ile:ochi-5.jpg, Mode: RGB
#ile:ochi-6.jpg, Mode: RGB

