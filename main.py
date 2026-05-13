import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, colorchooser
from PIL import Image, ImageTk
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask
import os

# Colores iniciales por defecto (Tuplas RGB)
color_centro_rgb = (0, 0, 0)       # Negro
color_borde_rgb = (0, 0, 0)        # Negro
color_fondo_rgb = (255, 255, 255)  # Blanco

def elegir_color_centro():
    global color_centro_rgb
    color = colorchooser.askcolor(title="Seleccionar color del centro")
    if color[0]:
        color_centro_rgb = tuple(map(int, color[0]))
        btn_color_centro.config(bg=color[1])

def elegir_color_borde():
    global color_borde_rgb
    color = colorchooser.askcolor(title="Seleccionar color de los bordes del QR")
    if color[0]:
        color_borde_rgb = tuple(map(int, color[0]))
        btn_color_borde.config(bg=color[1])

def elegir_color_fondo():
    global color_fondo_rgb
    color = colorchooser.askcolor(title="Seleccionar color de fondo general")
    if color[0]:
        color_fondo_rgb = tuple(map(int, color[0]))
        btn_color_fondo.config(bg=color[1])

# Función para generar el QR de texto libre
def generate_text_qr():
    texto_contenido = entry_texto.get("1.0", tk.END).strip()
    logo_path = logo_var.get()

    if not texto_contenido:
        messagebox.showerror("Error", "El campo de texto no puede estar vacío.")
        return

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(texto_contenido)
    qr.make(fit=True)

    # Renderizado con los 3 colores aplicados por separado
    img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=RoundedModuleDrawer(),
        color_mask=RadialGradiantColorMask(
            back_color=color_fondo_rgb,
            center_color=color_centro_rgb,
            edge_color=color_borde_rgb
        ),
        embeded_image_path=logo_path if os.path.exists(logo_path) else None
    )

    # Guardar el archivo
    save_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
    if save_path:
        img.save(save_path)
        messagebox.showinfo("Éxito", f"QR guardado como:\n{save_path}")
        mostrar_qr(save_path)

# Función para mostrar vista previa
def mostrar_qr(ruta):
    try:
        img = Image.open(ruta)
        img = img.resize((200, 200), Image.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)
        label_imagen_qr.config(image=img_tk)
        label_imagen_qr.image = img_tk
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo mostrar el QR.\n{str(e)}")

# Selección de logo
def seleccionar_logo():
    filetypes = (
        ("Imágenes PNG", "*.png"),
        ("Imágenes JPG", "*.jpg"),
        ("Imágenes JPEG", "*.jpeg"),
        ("Imágenes BMP", "*.bmp")
    )
    archivo = filedialog.askopenfilename(
        title="Seleccionar archivo de imagen",
        filetypes=filetypes
    )
    if archivo:
        logo_var.set(archivo)
        label_logo.config(text=os.path.basename(archivo))

# Interfaz Principal
root = tk.Tk()
root.title("Generador de QR Personalizado By JOSELUWEB SOLUCIONES")
root.configure(bg="#1974b0")

# Configurar peso de la columna principal para centrado real
root.columnconfigure(0, weight=1)

# Etiqueta de instrucción (alineada a la izquierda del texto)
label_instruccion = tk.Label(root, text="Pegue o escriba su texto aquí:", bg="#1974b0", fg="white", font=("Arial", 10, "bold"))
label_instruccion.grid(row=0, column=0, padx=15, pady=(10, 0), sticky="w")

# Caja de texto grande con scroll
entry_texto = scrolledtext.ScrolledText(root, width=70, height=8, wrap=tk.WORD)
entry_texto.grid(row=1, column=0, padx=15, pady=5, sticky="ew")

# Contenedor para personalización detallada de colores
frame_colores = tk.LabelFrame(root, text=" Configuración de Colores ", bg="#1974b0", fg="white", font=("Arial", 9, "bold"))
frame_colores.grid(row=2, column=0, padx=15, pady=10, sticky="ew")

# Centrar los elementos internos del contenedor de colores
for i in range(6):
    frame_colores.columnconfigure(i, weight=1)

# Selector Color Centro
tk.Label(frame_colores, text="Centro:", bg="#1974b0", fg="white").grid(row=0, column=0, padx=5, pady=5, sticky="e")
btn_color_centro = tk.Button(frame_colores, text="  ", bg="#000000", width=4, command=elegir_color_centro)
btn_color_centro.grid(row=0, column=1, padx=5, pady=5, sticky="w")

# Selector Color Borde de los módulos
tk.Label(frame_colores, text="Bordes:", bg="#1974b0", fg="white").grid(row=0, column=2, padx=5, pady=5, sticky="e")
btn_color_borde = tk.Button(frame_colores, text="  ", bg="#000000", width=4, command=elegir_color_borde)
btn_color_borde.grid(row=0, column=3, padx=5, pady=5, sticky="w")

# Selector Color Fondo general
tk.Label(frame_colores, text="Fondo:", bg="#1974b0", fg="white").grid(row=0, column=4, padx=5, pady=5, sticky="e")
btn_color_fondo = tk.Button(frame_colores, text="  ", bg="#ffffff", width=4, command=elegir_color_fondo)
btn_color_fondo.grid(row=0, column=5, padx=5, pady=5, sticky="w")

# Contenedor específico para la sección del Logo (Permite centrado perfecto)
frame_logo = tk.Frame(root, bg="#1974b0")
frame_logo.grid(row=3, column=0, padx=15, pady=5, sticky="ew")
frame_logo.columnconfigure(0, weight=1)

logo_var = tk.StringVar()
tk.Label(frame_logo, text="Logo (opcional):", bg="#1974b0", fg="white", font=("Arial", 9, "bold")).grid(row=0, column=0, pady=2)

btn_logo = tk.Button(frame_logo, text="Seleccionar Logo", command=seleccionar_logo)
btn_logo.grid(row=1, column=0, pady=15)

label_logo = tk.Label(frame_logo, text="Ningún logo seleccionado", bg="#1974b0", fg="lightgray", font=("Arial", 9, "italic"))
label_logo.grid(row=2, column=0, pady=2)

# Botón de generación (Centrado)
btn_generar = tk.Button(root, text="Generar QR de Texto", command=generate_text_qr, bg="white", fg="#1974b0", font=("Arial", 12, "bold"))
btn_generar.grid(row=4, column=0, pady=15)

# Vista previa (Centrada)
label_imagen_qr = tk.Label(root, bg="#1974b0")
label_imagen_qr.grid(row=5, column=0, pady=10)

root.mainloop()
