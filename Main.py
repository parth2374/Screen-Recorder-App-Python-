from tkinter import *
import pyscreenrec

root = Tk()
root.geometry("400x600")
root.title("Screen Recorder")
root.config(bg = "#fff")
root.resizable(False, False)

def start_rec():
    file = Filename.get()
    rec.start_recording(str(file + ".mp4"), 5)

def pause_rec():
    rec.pause_recording()

def resume_rec():
    rec.resume_recording()

def stop_rec():
    rec.stop_recording()

rec = pyscreenrec.ScreenRecorder()

# Icon
image_icon = PhotoImage(file = "Icon.png")
root.iconphoto(False, image_icon)

# Background Images
image1 = PhotoImage(file = "Yellow.png")
Label(root, image = image1, bg = "#fff").place(x = -2, y = 35)

image2 = PhotoImage(file = "Blue.png")
Label(root, image = image2, bg = "#fff").place(x = 223, y = 200)

# Heading
lbl = Label(root, text = "Screen Recorder", bg = "#fff", font = "arial 15 bold")
lbl.pack(pady = 20)

image3 = PhotoImage(file = "Recording.png")
Label(root, image = image3, bd = 0).pack(pady = 30)

# Entry
Filename = StringVar()
entry = Entry(root, textvariable = Filename, width = 18, font = "arial 15")
enrty.place(x = 100, y = 350)
Filename.set("Recording25")

# Buttons
start = Button(root, text = "Start", font = "arial 22", bd = 0, command = start_rec)
start.place(x = 140, y = 250)

image4 = PhotoImage(file = "Pause.png")
pause = Button(root, image = image4, bd = 0, bg = "#fff", command = pause_rec)
pause.place(x = 50, y = 450)

image5 = PhotoImage(file = "Resume.png")
resume = Button(root, image = image5, bd = 0, bg = "#fff", command = resume_rec)
resume.place(x = 150, y = 450)

image6 = PhotoImage(file = "Stop.png")
stop = Button(root, image = image6, bd = 0, bg = "#fff", command = stop_rec)
stop.place(x = 250, y = 450)

root.mainloop()