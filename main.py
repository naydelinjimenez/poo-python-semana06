class Empleado:
    def init(self, nombre, cargo, salario):
        self.nombre = nombre
        self.cargo = cargo
        self.__salario = salario

    def get_salario(self):
        return self.__salario

    def set_salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self.__salario = nuevo_salario
        else:
            print("El salario debe ser positivo")

    def calcular_salario(self):
        return self.__salario

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Cargo: {self.cargo}")
        print(f"Salario: ${self.calcular_salario()}")
# Clase derivada: Gerente (hereda de Empleado)
class Gerente(Empleado):
    def init(self, nombre, salario, bono):
        # Llamamos al constructor de la clase padre
        super().init(nombre, "Gerente", salario)
        self.bono = bono

    # Polimorfismo: sobrescribimos el método calcular_salario
    def calcular_salario(self):
        return self.get_salario() + self.bono

    # Crear objetos
    empleado1 = Empleado("Ana", "Asistente", 800)
    gerente1 = Gerente("Carlos", 1500, 500)
    # Mostrar información
    print("=== EMPLEADO ===")
    empleado1.mostrar_info()

    print("\n=== GERENTE ===")
    gerente1.mostrar_info()