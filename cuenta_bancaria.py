class CuentaBancaria:
    
    # 1. Método constructor (inicializa los atributos)
    def __init__(self, titular: str, numero_cuenta: str, saldo: float):
        self.titular = titular          # Atributo 1: Nombre del dueño
        self.numero_cuenta = numero_cuenta  # Atributo 2: Identificador único
        self.saldo = saldo              # Atributo 3: Dinero disponible

    # 2. Método para depositar dinero
    def depositar(self, cantidad: float):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"✅ Éxito: Se han depositado ${cantidad:.2f} en la cuenta de {self.titular}.")
        else:
            print("❌ Error: La cantidad a depositar debe ser mayor a cero.")

    # 3. Método para retirar dinero
    def retirar(self, cantidad: float):
        if cantidad > 0:
            if self.saldo >= cantidad:
                self.saldo -= cantidad
                print(f"✅ Éxito: Se han retirado ${cantidad:.2f} de la cuenta de {self.titular}.")
            else:
                print(f"❌ Error: Fondos insuficientes. Saldo actual: ${self.saldo:.2f}")
        else:
            print("❌ Error: La cantidad a retirar debe ser mayor a cero.")

    # 4. Método para mostrar la información de la cuenta
    def mostrar_informacion(self):
        print(f"--- Información de la Cuenta ---")
        print(f"Titular: {self.titular}")
        print(f"Número de Cuenta: {self.numero_cuenta}")
        print(f"Saldo Actual: ${self.saldo:.2f}")
        print("----------------------------------")


# ==========================================
# BLOQUE DE EJECUCIÓN (Creación de objetos)
# ==========================================
if __name__ == "__main__":
    print("🏦 SISTEMA DE GESTIÓN BANCARIA 🏦\n")

    # Creación del Objeto 1
    cuenta_ahorros = CuentaBancaria(titular="Ana García", numero_cuenta="ES-1234-5678", saldo=500.00)
    
    # Creación del Objeto 2
    cuenta_corriente = CuentaBancaria(titular="Carlos López", numero_cuenta="ES-8765-4321", saldo=1200.50)

    # Interactuando con el Objeto 1
    print("1. Operaciones con la cuenta de Ana:")
    cuenta_ahorros.mostrar_informacion()
    cuenta_ahorros.depositar(150.00)
    cuenta_ahorros.retirar(50.00)
    cuenta_ahorros.mostrar_informacion()  # Verificar el nuevo saldo
    print("\n")

    # Interactuando con el Objeto 2
    print("2. Operaciones con la cuenta de Carlos:")
    cuenta_corriente.mostrar_informacion()
    cuenta_corriente.retirar(1500.00)  # Esto debería generar un error de fondos insuficientes
    cuenta_corriente.depositar(300.00)
    cuenta_corriente.mostrar_informacion()  # Verificar el nuevo saldo