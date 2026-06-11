import tkinter as tk
import time
import math

# Window setup
root = tk.Tk()
root.title("Analog Clock with Numbers")

canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

center_x, center_y = 200, 200
clock_radius = 150

def draw_numbers():
    for i in range(1, 13):
        angle = math.radians(i * 30)
        x = center_x + (clock_radius - 25) * math.sin(angle)
        y = center_y - (clock_radius - 25) * math.cos(angle)
        canvas.create_text(x, y, text=str(i), font=("Roman", 14, "bold"))

def draw_hand(length, angle, width, color):
    angle = math.radians(angle)
    x = center_x + length * math.sin(angle)
    y = center_y - length * math.cos(angle)
    canvas.create_line(center_x, center_y, x, y, width=width, fill=color)

def update_clock():
    canvas.delete("all")

    # Clock circle
    canvas.create_oval(
        center_x - clock_radius,
        center_y - clock_radius,
        center_x + clock_radius,
        center_y + clock_radius
    )

    draw_numbers()

    # Current time
    t = time.localtime()
    seconds = t.tm_sec
    minutes = t.tm_min
    hours = t.tm_hour % 12

    # Angles
    sec_angle = seconds * 6
    min_angle = minutes * 6 + seconds * 0.1
    hour_angle = hours * 30 + minutes * 0.5

    # Hands
    draw_hand(100, sec_angle, 1, "red")
    draw_hand(80, min_angle, 3, "black")
    draw_hand(60, hour_angle, 5, "black")

    root.after(1000, update_clock)

update_clock()
root.mainloop()
