def translate(vietnamese):
    translation = ""
    for character in vietnamese:
        if character.lower() in "áàãạảắằẵẳặâấầẩẫậ":
            if character.isupper():
                translation = translation + "A"
            else:
                 translation = translation + "a"
        else:
            translation = translation + character

    return translation
text = input("nhập để dịch: ")
print(translate(text))