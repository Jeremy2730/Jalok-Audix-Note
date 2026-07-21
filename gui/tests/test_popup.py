import customtkinter as ctk

app = ctk.CTk()
app.geometry("500x300")

barra = ctk.CTkFrame(app, height=35)
barra.pack(fill="x")

popup = ctk.CTkFrame(
    app,
    fg_color="red",
    width=180,
    height=150
)

popup.place_forget()


def mostrar():
    print("Mostrar Popup")

    popup.place(
        x=10,
        y=35
    )

    popup.lift()


boton = ctk.CTkButton(
    barra,
    text="Archivo",
    width=80,
    command=mostrar
)

boton.pack(side="left", padx=5, pady=5)

app.mainloop()