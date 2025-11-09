from PIL import Image

picture="monro.jpg"

image=Image.open(picture)
red_picture, green_picture, blue_picture=image.split()

coordinates=(50, 0, 696, 522)
red_picture_left = red_picture.crop(coordinates)

coordinates=(25, 0, 671, 522)
red_picture_mid = red_picture.crop(coordinates)

blur_r=Image.blend(red_picture_left, red_picture_mid, 0.3)

coordinates=(0, 0, 646, 522)
blue_picture_right = blue_picture.crop(coordinates)

coordinates=(25, 0, 671, 522)
blue_picture_mid = blue_picture.crop(coordinates)

blur_b=Image.blend(blue_picture_right, blue_picture_mid, 0.3)

coordinates=(25, 0, 671, 522)
blur_g = green_picture.crop(coordinates)

new_picture=Image.merge("RGB", (blur_r, blur_g, blur_b))
new_picture.save("new_picture.jpg")

new_picture.thumbnail((80, 80))
new_picture.save("avatar_picture.jpg")