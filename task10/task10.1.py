from PIL import Image

img = Image.open("Открытка10.1.png")

crop_image = img.crop((100, 50, 200, 200))
crop_image.save("crop_image10.1.png")

crop_image.show()