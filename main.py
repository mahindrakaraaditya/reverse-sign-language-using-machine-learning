from tkinter import *
import tkinter.filedialog
import tkinter.messagebox as tmsg
from PIL import Image, ImageTk
import cv2
import tensorflow as tf
from functions import generate_image

def image_generator():
    letter = entry_field.get()
    generate_image(str(letter.capitalize()))
    img = cv2.imread('generated_image/generated_img.jpg')
    scaled_image = cv2.resize(img, None, fx=20, fy=20, interpolation=cv2.INTER_LINEAR)
    scaled_image = cv2.resize(scaled_image,(512,512))
    newimg = cv2.cvtColor(scaled_image, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(newimg)
    imgtk = ImageTk.PhotoImage(image=img)
    generated_image_frame.imgtk = imgtk
    generated_image_frame.configure(image=imgtk)
    print(letter)

root = Tk()
root.geometry("1200x700")
root.title("Image Generator")
root.resizable(0, 0)

MF = Frame(root, bd=8, bg="lightgray", relief=GROOVE)
MF.place(x=0, y=0, height=50, width=1200)

menu_label = Label(MF, text="Image Generator", font=("times new roman", 20, "bold"), bg="lightgray", fg="black", pady=0)
menu_label.pack(side=TOP, fill="x")

x = Label(root)
x.grid(row=1, column=0, padx=5, pady=50)

# Create a frame for buttons
button_frame = Frame(root)
button_frame.grid(row=2, column=0, columnspan=2, pady=10)

# Entry field to take letter as input
entry_field = Entry(button_frame, font=("times new roman", 20, "bold"), width=5)
entry_field.grid(row=0, column=0, padx=10)

# "Generate" button
generate_button = Button(button_frame, font=("times new roman", 20, "bold"), text='Generate', command=image_generator)
generate_button.grid(row=0, column=1, padx=10)

# Image frame to display generated image
generated_image_frame = Label(root)
generated_image_frame.grid(row=2, column=2, padx=5, pady=50)

root.mainloop()
