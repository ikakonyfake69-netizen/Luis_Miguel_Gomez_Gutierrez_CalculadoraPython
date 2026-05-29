# =========================================
# CALCULADORA SIMPLE CON ESTILOS
# =========================================

from tkinter import *

# -------------------------
# FUNCIÓN PARA SUMAR
# -------------------------
def sumar():
    try:
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())
        n3 = float(entrada3.get())
        n4 = float(entrada4.get())

        resultado = n1 + n2 + n3 + n4

        texto_resultado.config(
            text=f"Resultado: {resultado}",
            fg="#00ff88"
        )

    except:
        texto_resultado.config(
            text="Ingresa solo números",
            fg="red"
        )

# -------------------------
# VENTANA PRINCIPAL
# -------------------------
ventana = Tk()
ventana.title("Calculadora Simple")
ventana.geometry("400x500")
ventana.config(bg="#1e1e2f")

# -------------------------
# TÍTULO
# -------------------------
titulo = Label(
    ventana,
    text="Calculadora",
    bg="#1e1e2f",
    fg="white",
    font=("Arial", 24, "bold")
)
titulo.pack(pady=20)

# -------------------------
# ESTILO DE INPUTS
# -------------------------
estilo_input = {
    "font": ("Arial", 16),
    "bg": "#2d2d44",
    "fg": "white",
    "insertbackground": "white",
    "relief": FLAT,
    "justify": CENTER
}

entrada1 = Entry(ventana, **estilo_input)
entrada1.pack(pady=10, ipadx=10, ipady=10)

entrada2 = Entry(ventana, **estilo_input)
entrada2.pack(pady=10, ipadx=10, ipady=10)

entrada3 = Entry(ventana, **estilo_input)
entrada3.pack(pady=10, ipadx=10, ipady=10)

entrada4 = Entry(ventana, **estilo_input)
entrada4.pack(pady=10, ipadx=10, ipady=10)

# -------------------------
# BOTÓN
# -------------------------
boton = Button(
    ventana,
    text="SUMAR",
    command=sumar,
    bg="#00b894",
    fg="white",
    font=("Arial", 16, "bold"),
    relief=FLAT,
    cursor="hand2",
    activebackground="#00d1a0",
    width=15
)

boton.pack(pady=25, ipady=10)

# -------------------------
# RESULTADO
# -------------------------
texto_resultado = Label(
    ventana,
    text="Resultado: ",
    bg="#1e1e2f",
    fg="white",
    font=("Arial", 18, "bold")
)

texto_resultado.pack(pady=20)

# -------------------------
# EJECUTAR
# -------------------------
ventana.mainloop()