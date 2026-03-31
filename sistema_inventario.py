class Producto:
    def __init__(self,nombre,precio,cantidad):
        if nombre.strip() != "":
            self.nombre = nombre
        else:
            raise ValueError("Nombre invalido")
        if precio >= 0:
            self.precio = precio
        else:
            raise ValueError("Ingrese un valor positivo")
        if cantidad >= 0:
            self.cantidad = cantidad
        else:
            raise ValueError("Ingrese un valor positivo")

    def actualizar_precio(self,nuevo_precio):
        if nuevo_precio >= 0:
            self.precio = nuevo_precio
        else:
            raise ValueError("Ingrese un valor positivo")

    def actualizar_cantidad(self,nuevo_cantidad):
        if nuevo_cantidad >= 0:
            self.cantidad = nuevo_cantidad
        else:
            raise ValueError("Ingrese un valor positivo")

    def calcular_valor_total(self):
        return self.precio * self.cantidad

    def __str__(self):
        return f"Nombre: {self.nombre}, Precio: {self.precio}, Cantidad: {self.cantidad}"


class Inventario:
    def __init__(self):
        self.lista = []

    def agregar_producto(self,producto):
        self.lista.append(producto)

    def buscar_producto(self,nombre):
        for producto in self.lista:
            if producto.nombre.lower() == nombre.lower():
                return producto

        return None

    def calcular_valor_inventario(self):
        valor = 0
        for producto in self.lista:
            valor += (producto.precio * producto.cantidad)

        return valor

    def listar_productos(self):
        for producto in self.lista:
            print(producto)


def menu_principal(inventario):
    continuar = True
    while continuar:
        print("Menu principal")
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Listar productos")
        print("4. Calcular valor total del inventario")
        print("5. Salir")

        opcion = input("Ingrese su opcion: ")
        if opcion == "1":
            try:
                producto = input("Ingrese el nombre del producto: ")
                precio = float(input("Ingrese el precio del producto: "))
                cantidad = int(input("Ingrese el cantidad del producto: "))
                producto = Producto(producto,precio,cantidad)
                inventario.agregar_producto(producto)
            except ValueError as e:
                print(e)
        elif opcion == "2":
            try:
                producto = input("¿Que producto desea buscar?")
                resultado = inventario.buscar_producto(producto)
                if resultado == None:
                    print("Producto no encontrado")
                else:
                    print(resultado)
            except ValueError as e:
                print(e)
        elif opcion == "3":
            inventario.listar_productos()
        elif opcion == "4":
            valor = inventario.calcular_valor_inventario()
            print (valor)
        elif opcion == "5":
            print("Salir")
            continuar = False
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    inventario = Inventario()
    menu_principal(inventario)