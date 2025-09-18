from tkinter import *
from PIL import ImageTk, Image

root = Tk()
root.attributes("-fullscreen", True)
root.config(background="black")
root.minsize(500, 400)
root.title("DVD Player")

# Window exit
def close_window(event):
    root.destroy()
root.bind('<Escape>', close_window)

def toggle_fullscreen(event):
    root.attributes("-fullscreen", not root.attributes("-fullscreen"))
root.bind('<F11>', toggle_fullscreen)

# Load logo
logo_w, logo_h = 230, 150
dvd_logo = ImageTk.PhotoImage(Image.open("DVD_logo.png").resize((logo_w, logo_h)))
dvd_img = Label(root, image=dvd_logo, bg="black")
dvd_img.place(x=100, y=100)  # start position

# Movement (global variables)
dx, dy = 2, 2  # step size

def dvd_loop():
    global dx, dy  # now they update properly

    x, y = dvd_img.winfo_x(), dvd_img.winfo_y()
    win_w, win_h = root.winfo_width(), root.winfo_height()

    # Bounce horizontally
    if x + logo_w >= win_w or x <= 0:
        dx = -dx
    # Bounce vertically
    if y + logo_h >= win_h or y <= 0:
        dy = -dy

    dvd_img.place(x=x+dx, y=y+dy)
    root.after(2, dvd_loop)  # schedule next frame

# Start animation
dvd_loop()
root.mainloop()
