import tkinter as tk

COLORS = {
    "warm": (255, 215, 110),
    "natural": (255, 244, 210),
    "daylight": (215, 232, 255),
}

is_on = False
current_color = "warm"

def get_bulb_color(rgb, brightness):
    r, g, b = rgb
    ratio = brightness / 100
    r = int(245 - (245 - r) * ratio)
    g = int(245 - (245 - g) * ratio)
    b = int(245 - (245 - b) * ratio)
    return f"#{r:02x}{g:02x}{b:02x}"

def update_ui():
    brightness = brightness_slider.get()

    btn_warm.config(bg="white", fg="#333333")
    btn_natural.config(bg="white", fg="#333333")
    btn_daylight.config(bg="white", fg="#333333")

    if is_on:
        bulb_color = get_bulb_color(COLORS[current_color], brightness)
        canvas.itemconfig(bulb_circle, fill=bulb_color)
        status_label.config(text=f"{brightness}%")
        power_btn.config(text="조명 끄기")

        if current_color == "warm":
            btn_warm.config(bg="#2563EB", fg="white")
        elif current_color == "natural":
            btn_natural.config(bg="#2563EB", fg="white")
        elif current_color == "daylight":
            btn_daylight.config(bg="#2563EB", fg="white")
    else:
        canvas.itemconfig(bulb_circle, fill="#F3F4F6")
        status_label.config(text="꺼짐")
        power_btn.config(text="조명 켜기")

def toggle_power():
    global is_on
    is_on = not is_on
    update_ui()

def select_warm():
    global is_on, current_color
    is_on = True
    current_color = "warm"
    update_ui()

def select_natural():
    global is_on, current_color
    is_on = True
    current_color = "natural"
    update_ui()

def select_daylight():
    global is_on, current_color
    is_on = True
    current_color = "daylight"
    update_ui()

window = tk.Tk()
window.title("스마트 조명")
window.geometry("340x540")
window.configure(bg="#F3F4F6")

card = tk.Frame(window, bg="white", bd=1, relief="solid")
card.pack(padx=15, pady=15, fill="both", expand=True)

tk.Label(card, text="스마트 조명", font=("맑은 고딕", 12, "bold"), bg="white").pack(anchor="w", padx=20, pady=15)

canvas = tk.Canvas(card, width=150, height=150, bg="white", highlightthickness=0)
canvas.pack()
bulb_circle = canvas.create_oval(15, 15, 135, 135, fill="#F3F4F6", outline="#E5E7EB", width=2)
canvas.create_text(75, 75, text="💡", font=("맑은 고딕", 24))

status_label = tk.Label(card, text="꺼짐", font=("맑은 고딕", 16, "bold"), bg="white")
status_label.pack(pady=10)

power_btn = tk.Button(card, text="조명 켜기", font=("맑은 고딕", 10, "bold"), bg="#2563EB", fg="white", width=16, height=2, command=toggle_power)
power_btn.pack(pady=10)

tk.Label(card, text="밝기", font=("맑은 고딕", 10, "bold"), bg="white").pack(anchor="w", padx=20, pady=(15, 0))

brightness_slider = tk.Scale(card, from_=1, to=100, orient="horizontal", bg="white", showvalue=False, command=lambda val: update_ui())
brightness_slider.set(53)
brightness_slider.pack(fill="x", padx=20, pady=5)

tk.Label(card, text="색온도", font=("맑은 고딕", 10, "bold"), bg="white").pack(anchor="w", padx=20, pady=(15, 5))

color_frame = tk.Frame(card, bg="white")
color_frame.pack(fill="x", padx=20)

btn_warm = tk.Button(color_frame, text="전구색", width=8, height=2, command=select_warm)
btn_natural = tk.Button(color_frame, text="주백색", width=8, height=2, command=select_natural)
btn_daylight = tk.Button(color_frame, text="주광색", width=8, height=2, command=select_daylight)

btn_warm.grid(row=0, column=0, padx=4)
btn_natural.grid(row=0, column=1, padx=4)
btn_daylight.grid(row=0, column=2, padx=4)

update_ui()
window.mainloop()
