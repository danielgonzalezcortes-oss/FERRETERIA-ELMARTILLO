# Ferretería El Martillo

Proyecto final de **Fundamentos de Programación Imperativa** — Universidad del Valle.

Aplicación de escritorio hecha en Python con Tkinter para manejar las ventas de
mostrador de la ferretería "El Martillo". Permite buscar productos, armar un
carrito de compra, aplicar descuento por venta mayorista y procesar la venta
actualizando el inventario.

## Integrantes

- Daniel Fernando González Cortés
- Jacobo Murillo

## Requisitos

- Python 3
- Tkinter (viene incluido con Python en la mayoría de instalaciones)

No se necesita instalar ninguna librería externa.

## Cómo ejecutar el programa

1. Clonar o descargar este repositorio.
2. Asegurarse de que el archivo `logo.png` esté en la misma carpeta que el
   script principal.
3. Desde la terminal, ubicarse en la carpeta del proyecto y ejecutar:

   ```bash
   python3 ferreteria3107.py
   ```

4. Se abre la ventana principal de la aplicación.

## Cómo usar la aplicación

1. Escribir el **código del producto** y dar clic en **Buscar Producto** para
   ver su descripción y precio.
2. Escribir la **cantidad solicitada** y dar clic en **Añadir al Carrito**.
   El programa valida que la cantidad sea numérica, mayor que cero y que no
   supere el stock disponible.
3. Repetir el paso anterior por cada producto que se quiera agregar.
4. Si la compra es al por mayor, marcar la casilla **Aplicar descuento
   mayorista (10%)** antes de procesar la venta.
5. Dar clic en **Procesar Venta** para ver el resumen (subtotal, descuento y
   total) y descontar las cantidades vendidas del inventario.
6. **Vaciar Carrito** borra todo lo que se había agregado sin procesar la
   venta.
7. **Ver Inventario** abre una ventana aparte con la lista completa de
   productos y el stock disponible en ese momento.

## Estructura del proyecto

```
├── ferreteria3107.py   # Código fuente principal
├── logo.png           # Logo que se muestra en la ventana
└── README.md          # Este archivo
```
