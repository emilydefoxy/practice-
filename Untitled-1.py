channel_name = "my husband name Brandon"
print(channel_name.upper())
character_name = "sunny"
print(f"{character_name} is my cat, she is very naughty")
character_age = "3"
print(f"she is {character_age} years old and have three colours")
print(channel_name.upper().islower())
print(len(channel_name))
print(channel_name[16])
print(channel_name.index("Brandon"))
print(channel_name.replace("Brandon","emily"))
for o in "my husband name Brandon":
    print(o)
ahappyfamily = "emily and brandon is happy family"
print("happy family" in ahappyfamily)    
txt = "sunny is the best naughty cat"
if "naughty" in txt:
    print("yes, 'naughty' is the most naughty cat")
    print(24)
    number = 2.67
    print(str(number) + " is my age after 3 years")
    print(abs(-7))
    print(pow(1,4))
    print(4%3)
    import math
    print(math.floor(number))
    print(math.ceil(4.6))
    print(math.sqrt(81))
    cats = ["sunny","milo","piggy"]
    age = [3,2,4]
    cats.extend(age)