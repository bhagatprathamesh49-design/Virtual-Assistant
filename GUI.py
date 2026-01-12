from tkinter import*
from PIL import Image, ImageTk
import speech_to_text
import action

root = Tk()
root.title("Vruk Assistant")
root.geometry("550x675")
root.resizable(False, False)
root.config(bg="#DC143C")

def ask():
    user_val = speech_to_text.speech_to_text()
    bot_val = action.Action(user_val)
    text.insert(END, "User---> : " + user_val + "\n")
    if bot_val != None:
        text.insert(END, "Vruk---> : " +str(bot_val)+ "\n")
    if bot_val == "Ok. Goodbye!":
        root.destroy()



def delete():
    text.delete('1.0', END)


def send():
    send = entry.get()
    bot = action.Action(send)
    text.insert(END, "User---> : " + send + "\n")
    if bot != None:
        text.insert(END, "Vruk---> : " +str(bot)+ "\n")
    if bot == "Ok. Goodbye!":
        root.destroy()


frame = LabelFrame(root, padx=100, pady= 7, borderwidth= 3, relief="raised")
frame.config(bg="#DC143C")
frame.grid(row=0, column=1, padx=65, pady= 10)

text_label = Label(frame, text="Vruk", font=("Ethnocentric", 30, "bold"), fg="#111111", bg="#DC143C")
text_label.grid(row=0, column=0, padx=10, pady=10)


image = ImageTk.PhotoImage(Image.open("C:\\Users\\Prathamesh\\AppData\\Local\\Programs\\Python\\Python313\\Virtual Assistant\\city-wolf.jpg").resize((200, 250)))
image_label = Label(frame, image=image)
image_label.grid(row=1, column=0, pady=10)


text = Text(root, font=("Ethnocentric", 12, "bold" ), fg="#111111", bg="#FF6347")
text.grid(row=2, column=0)
text.place(x=70, y=395, width=400, height=100)


entry = Entry(root, justify=CENTER, font=("Ethnocentric", 12, "bold" ), fg="#111111", bg="#47C5FF")
entry.place(x=85, y=520, width=375, height=30)


Button1 = Button(root, text="ASK", font=("Ethnocentric", 12, "bold" ), bg="#90EE90", pady=12, padx=25, borderwidth=3, relief=SOLID, command=ask)
Button1.place(x=30, y=570)

Button2 = Button(root, text="Delete", font=("Ethnocentric", 12, "bold" ), bg="#90EE90", pady=12, padx=25, borderwidth=3, relief=SOLID, command=delete)
Button2.place(x=175, y=570)

Button3 = Button(root, text="Send", font=("Ethnocentric", 12, "bold" ), bg="#90EE90", pady=12, padx=25, borderwidth=3, relief=SOLID, command=send)
Button3.place(x=360, y=570)








root.mainloop()
