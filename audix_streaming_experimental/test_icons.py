import customtkinter as ctk
from PIL import Image

ctk.set_appearance_mode("Dark")

app = ctk.CTk()

img = ctk.CTkImage(
    light_image=Image.open("audix_app/resources/icons_png/mic.png"),
    dark_image=Image.open("audix_app/resources/icons_png/mic.png"),
    size=(32, 32)
)

btn = ctk.CTkButton(
    app,
    text="",
    image=img,
    width=60,
    height=60
)

btn.pack(padx=20, pady=20)

app.mainloop()