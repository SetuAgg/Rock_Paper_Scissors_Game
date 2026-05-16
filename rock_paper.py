from tkinter import *
from PIL import Image, ImageTk
from random import randint

window = Tk()
window.title("Rock Paper Scissors")
window.configure(background="black")



IMG_SIZE = (150, 150)

image_rock1 = ImageTk.PhotoImage(Image.open("Images/left_rock.jpeg").resize(IMG_SIZE))
image_paper1 = ImageTk.PhotoImage(Image.open("Images/left_paper.png").resize(IMG_SIZE))
image_scissors1 = ImageTk.PhotoImage(Image.open("Images/left_scissor.jpeg").resize(IMG_SIZE))

image_rock2 = ImageTk.PhotoImage(Image.open("Images/right_rock.jpeg").resize(IMG_SIZE))
image_paper2 = ImageTk.PhotoImage(Image.open("Images/right_paper.png").resize(IMG_SIZE))
image_scissors2 = ImageTk.PhotoImage(Image.open("Images/right_scissor.jpeg").resize(IMG_SIZE))



label_player = Label(window, image=image_scissors1)
label_computer = Label(window, image=image_scissors2)
label_computer.grid(row=1, column=4, padx=20)
label_player.grid(row=1, column=0, padx=20)

computer_score = Label(window, text=0, font=("Arial", 60, "bold"), fg="red")
player_score = Label(window, text=0, font=("Arial", 60, "bold"), fg="red")
computer_score.grid(row=1, column=3, padx=20)
player_score.grid(row=1, column=1, padx=20)



player_indicator = Label(window,  font=("Arial", 40, "bold"), text="PLAYER", fg="blue", bg="orange")
computer_indicator = Label(window, font=("Arial", 40, "bold"), text="COMPUTER", fg="blue", bg="orange")
player_indicator.grid(row=0, column=0, columnspan=2, pady=10)
computer_indicator.grid(row=0, column=3, columnspan=2, pady=10)


def updateMessage(a):
    final_message["text"] = a

def Computer_Update():
    final = int(computer_score["text"])
    final += 1
    computer_score["text"] = str(final)

def Player_Update():
    final = int(player_score["text"])
    final += 1
    player_score["text"] = str(final)

def winner_check(p,c):
    if p == c:
       updateMessage("It's a Tie!")
    elif p == "rock":
        if c == "paper":
            updateMessage("Computer Wins!")
            Computer_Update()
        else:
            updateMessage("Player Wins!")
            Player_Update()
    elif p == "paper":
        if c == "scissors":
            updateMessage("Computer Wins!")
            Computer_Update()
        else:
            updateMessage("Player Wins!")
            Player_Update()
    elif p == "scissors":
        if c == "rock":
            updateMessage("Computer Wins!")
            Computer_Update()
        else:
            updateMessage("Player Wins!")
            Player_Update() 
    else:
        pass

to_select = ["rock", "paper", "scissors"]

def choice_update(a):
    choice_computer = to_select[randint(0,2)]
    if choice_computer == "rock":
        label_computer.configure(image=image_rock2)
    elif choice_computer == "paper":
        label_computer.configure(image=image_paper2)
    else:
        label_computer.configure(image=image_scissors2)

    if a == "rock":
        label_player.configure(image=image_rock1)
    elif a == "paper":
        label_player.configure(image=image_paper1)
    else:
        label_player.configure(image=image_scissors1)

    winner_check(a, choice_computer)

final_message = Label(window, font=("Arial", 40, "bold"), bg="red", fg="white")
final_message.grid(row=3, column=0, columnspan=5, pady=20)


button_rock = Button(window, text="Rock", width=16, height=3, 
                     font = ("Arial", 20 , "bold"), bg="yellow", fg="red", command = lambda:choice_update("rock")).grid(row=2, column=1)
button_paper = Button(window, text="Paper", width=16, height=3,
                      font = ("Arial", 20 , "bold"), bg="yellow", fg="red", command = lambda:choice_update("paper")).grid(row=2, column=2)
button_scissors = Button(window, text="Scissors", width=16, height=3, 
                         font = ("Arial", 20 , "bold"), bg="yellow", fg="red", command = lambda:choice_update("scissors")).grid(row=2, column=3)

window.mainloop()
