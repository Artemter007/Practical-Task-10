from PIL import Image, ImageDraw, ImageFont

otkritki = {"Новый год": "Открытки10.2/Новый год10.2.jpg",
            "День рождения": "Открытки10.2/Открытка на день рождение10.2.jpg",
            "Пасха": "Открытки10.2/Пасха10.2.jpg"}

prazdnik = input("Какой сейчас праздник? ")
name = input("Кого поздравляем? ")

if prazdnik in otkritki:
    img = Image.open(otkritki[prazdnik])
    draw = ImageDraw.Draw(img)

    text = f"{name}, поздравляю!"

    font = ImageFont.truetype("arial.ttf", 50)

    draw.text((img.width // 2 - 50, 25), text, font = font, fill = "black")

    draw.text((img.width // 2 - 52, 25), text, font = font, fill="red")

    img.save("pozdravlenie.png")
    img.show()
else:
    print("Открытка не найдена")