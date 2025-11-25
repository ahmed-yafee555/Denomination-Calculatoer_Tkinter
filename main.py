from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title('Denomination Counter')
root.configure(bg = "Light blue")
root.geometry('650x400')


upload = Image.open('media/image.png')
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg='light blue')
label.place(x=180, y=20)

label1 = Label(root, text="Hey user! Welcome to Denomination Counter Application")
label1.place(relx=0.5, y=340, anchor= CENTER)





root.mainloop()