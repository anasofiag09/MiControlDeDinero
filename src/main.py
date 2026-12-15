# Esta es una super aplicacion para registrar ingresos y gastos miau

def laBienvenida():
    print("----------------------")
    print("     MI CONTROL DE DINERO     ")
    print("----------------------")
    print("Bienvenida a tu administrador financiero")

def mostrarMenu():
    print("\n--- MENu PRINCIPAL ---")
    print("1. Registra tus ingresos leona")
    print("2. Registra tus gastos laona")
    print("3. Consulta tu saldo leona")
    print("4. mira tus movimientos leona")
    print("5. Salir (cada dia mas millonarias)")

    papoi = input("Selecciona uno de estos numeros: ")
    return papoi

def iniciarapp():
    laBienvenida()
    papoi = mostrarMenu()
    print("Elegiste el numero : ", papoi, "leona")


if __name__ == "__main__":
    iniciarapp()
    