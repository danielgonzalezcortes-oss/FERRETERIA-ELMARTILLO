import tkinter as tk
from tkinter import ttk, messagebox

inventario = [
    ["01", "Martillo", 30, 25000],
    ["02", "Taladro", 30, 180000],
    ["03", "Destornillador", 30, 12000],
    ["04", "Alicate", 30, 18000],
    ["05", "Llave inglesa", 30, 22000],
    ["06", "Flexómetro", 30, 15000],
    ["07", "Nivel", 30, 30000],
    ["08", "Serrucho", 30, 28000],
    ["09", "Cincel", 30, 10000],
    ["10", "Brocha", 30, 8000],
    ["11", "Rodillo", 30, 14000],
    ["12", "Cinta aislante", 30, 5000],
    ["13", "Tornillos", 30, 7000],
    ["14", "Clavos", 30, 6000],
    ["15", "Tuercas", 30, 9000],
    ["16", "Arandelas", 30, 5000],
    ["17", "Pegante", 30, 11000],
    ["18", "Cemento", 30, 35000],
    ["19", "Lija", 30, 4000],
    ["20", "Guantes de trabajo", 30, 13000]]

carrito = []

def buscar_producto(lista, codigo, posicion=0):
    if posicion == len(lista):
        return None
    if lista[posicion][0] == codigo:
        return lista[posicion]
    return buscar_producto(
        lista,codigo,posicion + 1)

def calcular_subtotal(lista, posicion=0):
    if posicion == len(lista):
        return 0
    return (
        lista[posicion][1] * lista[posicion][2]+ calcular_subtotal(lista, posicion + 1))

def verificar_stock(lista, limite, posicion=0):
    if posicion == len(lista):
        return False
    if lista[posicion][1] > limite:
        return True
    return verificar_stock(lista,limite,posicion + 1)

def actualizar_stock(lista, posicion=0):
    if posicion == len(lista):
        return

    codigo = lista[posicion][0]
    cantidad = lista[posicion][1]
    producto = buscar_producto(
        inventario,codigo)

    producto[2] = producto[2] - cantidad
    actualizar_stock(lista,posicion + 1)

def llenar_tabla(tabla, posicion=0):
    if posicion == len(inventario):
        return
    producto = inventario[posicion]

    tabla.insert(
        "",
        "end",
        values=(
            producto[0],
            producto[1],
            producto[2],
            producto[3]))

    llenar_tabla(
        tabla,
        posicion + 1)
    
def mostrar_producto():
    codigo = entrada_codigo.get()
    producto = buscar_producto(
        inventario,codigo)
    if producto == None:
        messagebox.showerror(
            "Error","Producto no encontrado.")
        return
    entrada_descripcion.delete(0, tk.END)
    entrada_precio.delete(0, tk.END)

    entrada_descripcion.insert(0, producto[1])
    entrada_precio.insert(0, producto[3])

def añadir_carrito():
    codigo = entrada_codigo.get()
    cantidad_texto = entrada_cantidad.get()

    if codigo == "" or cantidad_texto == "":
        messagebox.showerror(
            "Error","Complete todos los campos.")
        return
    if cantidad_texto.isdigit() == False:
        messagebox.showerror(
            "Error","La cantidad debe ser numérica.")
        return
    cantidad = int(cantidad_texto)
    if cantidad <= 0:
        messagebox.showerror("Error","Cantidad inválida.")
        return
    producto = buscar_producto(inventario,codigo)
    if producto == None:
        messagebox.showerror("Error","El producto no existe.")
        return
    if cantidad > producto[2]:
        messagebox.showerror("Error","Inventario insuficiente.")
        return
    carrito.append(
        [
            producto[0],
            cantidad,
            producto[3]
        ])

    tabla_carrito.insert(
        "",
        "end",
        values=(
            producto[0],
            producto[1],
            cantidad,
            producto[3]
        ))

    entrada_codigo.delete(0, tk.END)
    entrada_descripcion.delete(0, tk.END)
    entrada_cantidad.delete(0, tk.END)
    entrada_precio.delete(0, tk.END)


def procesar_venta():
    if len(carrito) == 0:
        messagebox.showerror("Error","El carrito está vacío.")
        return

    subtotal = calcular_subtotal(carrito)
    descuento = 0

    if mayorista.get() == 1:
        descuento = subtotal * 0.10

    total = subtotal - descuento
    alerta = verificar_stock(carrito,20)

    actualizar_stock(carrito)

    texto = "VENTA REALIZADA\n\n"
    texto += "Subtotal: $" + str(subtotal)
    texto += "\nDescuento: $" + str(int(descuento))
    texto += "\nTotal: $" + str(int(total))

    if alerta:
        texto += "\n\nAlerta de cantidad."
    messagebox.showinfo("Venta",texto)

    carrito.clear()
    tabla_carrito.delete(*tabla_carrito.get_children())

def vaciar_carrito():
    carrito.clear()
    tabla_carrito.delete(*tabla_carrito.get_children())
    messagebox.showinfo(
        "Carrito",
        "Carrito vaciado.")

def mostrar_inventario():
    ventana2 = tk.Toplevel()
    ventana2.title("Inventario")
    ventana2.geometry("700x550")
    tabla = ttk.Treeview(
        ventana2,
        columns=(
            "codigo",
            "descripcion",
            "stock",
            "precio"
        ),show="headings",height=18)

    tabla.heading("codigo", text="Código")
    tabla.heading("descripcion", text="Descripción")
    tabla.heading("stock", text="Disponible")
    tabla.heading("precio", text="Precio")

    tabla.column("codigo", width=80)
    tabla.column("descripcion", width=250)
    tabla.column("stock", width=100)
    tabla.column("precio", width=120)
    tabla.pack(padx=20,pady=20)
    llenar_tabla(tabla)
    
ventana = tk.Tk()
ventana.title("Ferretería El Martillo")
ventana.geometry("830x700")
ventana.resizable(False, False)

logo = tk.PhotoImage(file="logo.png")
logo = logo.subsample(8,10)

imagen_logo = tk.Label(ventana,image=logo)
imagen_logo.place(x=610,y=5)
titulo = tk.Label(ventana,
    text="FERRETERÍA EL MARTILLO",
    font=("Arial",22,"bold"))

titulo.grid(row=0,column=0,columnspan=4,pady=20)
tk.Label(ventana,text="Código del producto:").grid(row=1,column=0,padx=10,pady=8)
entrada_codigo = tk.Entry(ventana,width=25)
entrada_codigo.grid(row=1,column=1)

tk.Label(ventana,text="Descripción:").grid(row=2,column=0,padx=10,pady=8)

entrada_descripcion = tk.Entry(ventana,width=25)
entrada_descripcion.grid(row=2,column=1)

tk.Label(ventana,text="Cantidad solicitada:").grid(row=3,column=0,padx=10,pady=8)
entrada_cantidad = tk.Entry(ventana,width=25)
entrada_cantidad.grid(row=3,column=1)

tk.Label(ventana,text="Precio unitario:").grid(row=4,column=0,padx=10,pady=8)

entrada_precio = tk.Entry(ventana,width=25)
entrada_precio.grid(row=4,column=1)
mayorista = tk.IntVar()

check_mayorista = tk.Checkbutton(ventana,text="Aplicar descuento mayorista (10%)",variable=mayorista)
check_mayorista.grid(row=6,column=0,columnspan=2,pady=10)

boton_buscar = tk.Button(ventana,text="Buscar Producto",width=20,command=mostrar_producto)
boton_buscar.grid(row=1,column=2,padx=10)

boton_agregar = tk.Button(ventana,text="Añadir al Carrito",width=20,command=añadir_carrito)
boton_agregar.grid(row=3,column=2,padx=10)

boton_venta = tk.Button(ventana,text="Procesar Venta",width=20,command=procesar_venta)
boton_venta.grid(row=4,column=2,padx=10)

boton_vaciar = tk.Button(ventana,text="Vaciar Carrito",width=20,command=vaciar_carrito)
boton_vaciar.grid(row=5,column=2,padx=10)

boton_inventario = tk.Button(ventana,text="Ver Inventario",width=20,command=mostrar_inventario)
boton_inventario.grid(row=6,column=2,padx=10)

tk.Label(ventana,text="CARRITO DE COMPRA",font=("Arial",14,"bold")).grid(row=8,column=0,columnspan=4,pady=15)
tabla_carrito = ttk.Treeview(
    ventana,
    columns=(
        "codigo",
        "descripcion",
        "cantidad",
        "precio"
    ),
    show="headings",height=10)

tabla_carrito.heading("codigo",text="Código")
tabla_carrito.heading("descripcion",text="Descripción")
tabla_carrito.heading("cantidad",text="Cantidad")
tabla_carrito.heading("precio",text="Precio Unitario")
tabla_carrito.column("codigo",width=100)
tabla_carrito.column("descripcion",width=250)
tabla_carrito.column("cantidad",width=100)
tabla_carrito.column("precio",width=150)
tabla_carrito.grid(row=9,column=0,columnspan=4,padx=85,pady=10)

ventana.mainloop()

