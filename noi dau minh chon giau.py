welcome = "LET'S PLAY MATH!"
print(welcome.upper())
agree_no = input("choose yes/no to play:")

if agree_no == "yes":
    print("Let's play!")
    question1= "the first question: 2**3=?"
    print(question1)
    print("you have 3 times to guess")
    dapan=8
    answer= int(input(":"))
    gioihan= 2
    luotdoan=0
    while answer != dapan:
        print("XXX you wrong \n you have", gioihan - luotdoan,"time guess left")
        if luotdoan < gioihan:
            answer1 = int(input("my answer:"))
            luotdoan += 1
        else:
            break
    if answer == dapan:
        print("good job,next question")
        exit(0)

if agree_no == "no":
    print("see you soon!")
else:
    print("oopsie,see you next time")
