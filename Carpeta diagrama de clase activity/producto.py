class Product:

    def __init__(self, codigo, nombre, precio, cantidad):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def mostrar_informacion(self):
        print("Codigo:", self.codigo)
        print("Nombre:", self.nombre)
        print("Precio:", self.precio)
        print("Cantidad:", self.cantidad)

    def actualizar_precio(self, nuevo_precio):
        self.precio = nuevo_precio

    def aumentar_existencias(self, cantidad):
        if cantidad > 0:
            self.cantidad += cantidad
    

product1 = Product (101, "Teclado", 80000, 10)
product2 = Product (102, "Mouse", 45000, 15)
product3 = Product (103, "Pantalla", 75000, 25)

product1.mostrar_informacion()
product2.mostrar_informacion()
product3.mostrar_informacion()

print("DESPUES DE ACTUALIZAR")

product1.aumentar_existencias(4)
product3.actualizar_precio(65000)

product1.mostrar_informacion()
product2.mostrar_informacion()
product3.mostrar_informacion()

print("HOLA MUNDO")