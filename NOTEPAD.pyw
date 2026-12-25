import ctypes
import tkinter as tk
from tkinter import filedialog, messagebox
import time

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    ctypes.windll.user32.SetProcessDPIAware()

ventana = tk.Tk()
ventana.title("Mi ventana")
ventana.geometry("700x350+100+100")
ventana.minsize(700, 350)
ventana.iconbitmap("Icon.ico")
ventana.resizable(True, True)
ventana.configure(bg="#29292b")

rectangulo2 = tk.Frame(ventana, width=350, height=5, bg="#202020")
rectangulo2.pack(fill="x")

etiqueta = tk.Label(rectangulo2)
etiqueta.config(text="NOTEPAD", bg="#29292b", fg="#A7FCF9", font=("Arial", 25, "italic", "bold"))
etiqueta.pack()

rectangulo = tk.Frame(ventana, width=350, height=5, bg="#A7FCF9")
rectangulo.pack(fill="x")

barra_herramientas = tk.Frame(ventana, bg="#29292b")
barra_herramientas.pack(fill="x", padx=28, pady=(16, 12))

traducciones = {
    "Español": {
        "titulo": "NOTEPAD",
        "guardar": "Guardar",
        "dialogo_guardar": "Guardar texto",
        "tipo_texto": "Archivo de texto",
        "todos": "Todos los archivos",
        "guardado_titulo": "Texto guardado",
        "guardado_mensaje": "El archivo se guardó correctamente.",
        "error_titulo": "Error al guardar",
        "error_mensaje": "No se pudo guardar el archivo:",
    },
    "English": {
        "titulo": "NOTEPAD",
        "guardar": "Save",
        "dialogo_guardar": "Save text",
        "tipo_texto": "Text file",
        "todos": "All files",
        "guardado_titulo": "Text saved",
        "guardado_mensaje": "The file was saved successfully.",
        "error_titulo": "Save error",
        "error_mensaje": "The file could not be saved:",
    },
}

idioma_actual = tk.StringVar(value="Español")

boton_guardar = tk.Button(
    barra_herramientas,
    text=traducciones["Español"]["guardar"],
    command=lambda: guardar_texto(),
    bg="#1d1d1f",
    fg="#A7FCF9",
    font=("Arial", 11, "bold", "italic"),
    relief="flat",
    padx=12,
    pady=8,
)
boton_guardar.pack(side="left")

selector_idioma = tk.Frame(barra_herramientas, bg="#29292b")
selector_idioma.pack(side="left", padx=(6, 0))

icono_traductor = tk.PhotoImage(file="translate-icon.png").subsample(12, 12)

tk.Label(
    selector_idioma,
    image=icono_traductor,
    bg="#29292b",
).pack(side="left", padx=(0, 10))

idiomas = tk.Menubutton(
    selector_idioma,
    textvariable=idioma_actual,
    indicatoron=False,
    bg="#1d1d1f",
    fg="white",
    activebackground="#29292b",
    activeforeground="#A7FCF9",
    highlightthickness=1,
    highlightbackground="#A7FCF9",
    highlightcolor="#A7FCF9",
    relief="flat",
    borderwidth=0,
    padx=10,
    pady=7,
    width=9,
    font=("Arial", 11),
)
idiomas.pack(side="left")

menu_idiomas = tk.Menu(
    idiomas,
    tearoff=False,
)
menu_idiomas.config(
    bg="#1d1d1f",
    fg="white",
    activebackground="#29292b",
    activeforeground="#A7FCF9",
    relief="flat",
    borderwidth=1,
)
menu_idiomas.add_radiobutton(
    label="Español",
    variable=idioma_actual,
    value="Español",
    command=lambda: cambiar_idioma(),
)
menu_idiomas.add_radiobutton(
    label="English",
    variable=idioma_actual,
    value="English",
    command=lambda: cambiar_idioma(),
)
idiomas.config(menu=menu_idiomas)

TextLabel = tk.Label(
    barra_herramientas,
    bg="#29292b",
    fg="#A7FCF9",
    font=("Arial", 12, "italic", "bold"),
)
TextLabel.pack(side="right")

def actualizar_reloj():
    if idioma_actual.get() == "English":
        TextLabel.config(text=time.strftime("%m/%d/%Y %I:%M %p"))
    else:
        TextLabel.config(text=time.strftime("%d/%m/%Y %H:%M"))
    ventana.after(1000, actualizar_reloj)


def guardar_texto():
    textos = traducciones[idioma_actual.get()]
    ruta = filedialog.asksaveasfilename(
        title=textos["dialogo_guardar"],
        defaultextension=".txt",
        filetypes=[(textos["tipo_texto"], "*.txt"), (textos["todos"], "*.*")],
    )
    if not ruta:
        return

    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write(area_texto.get("1.0", "end-1c"))
        messagebox.showinfo(textos["guardado_titulo"], textos["guardado_mensaje"])
    except OSError as error:
        messagebox.showerror(
            textos["error_titulo"],
            f"{textos['error_mensaje']} \n{error}",
        )


def cambiar_idioma(_evento=None):
    textos = traducciones[idioma_actual.get()]
    ventana.title(textos["titulo"])
    boton_guardar.config(text=textos["guardar"])
    actualizar_reloj()
area_texto = tk.Text(
    ventana,
    wrap="word",
    bg="#1d1d1f",
    fg="white",
    insertbackground="white",
    font=("Arial", 11),
    relief="flat",
    padx=8,
    pady=8,
)
area_texto.pack(fill="both", expand=True, padx=10, pady=5)

actualizar_reloj()

ventana.mainloop()
