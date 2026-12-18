#hacer un ejercicio donde si un usuario ingresa su edad mostrar si este es mayor de edad
import tkinter as tk
ventana=tk.Tk() #aca se esta creado una ventana
ventana.title("Este es mi ventana")
ventana.geometry("500x500")
ventana.resizable(False,False)

titulo=tk.Label(
    ventana,
    text="Introducir su edad",
    font=("arial",20,"bold"),
    background=("red"),
    fg="white"
)
titulo.pack(pady=30)

#campo para ingresar tu edad
edad=tk.Entry(
    font=("arial",20,"bold"),
    justify="center"
)
edad.pack(pady=50)

def verifica():
    entrada=edad.get()
    print("entrada")
    if(entrada==""):
        titulo.config(
            text="debe introducir algo"    
        )
        return
    try:
        a=int(entrada)
        if(a>21):
            titulo.config(
                text=("usted es mayor de edad")
            )
            return
        else:
            titulo.config(
                text=("usted es menor de edad")
            )
            return
    except ValueError:
        titulo.config(
            text="solo debe ingresar numeros"
        )
        return
#boton
botonEdad=tk.Button(
    text="verifica",
    command=verifica,
)
botonEdad.pack(pady=10)

ventana.mainloop(0)
