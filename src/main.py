# Esta es una super aplicacion para registrar ingresos y gastos miau
totalIngresos = 0
totalGastos = 0
movimientos = []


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

def registrarIngreso():
    global totalIngresos #para modificar o utilizar la variable que ya fue creada fuera de la funcion
    ingresodineroLeona = float(input("Cuánto dinero ingreso?: "))

    totalIngresos = totalIngresos + ingresodineroLeona #acumular los ingresos leona

    movimientos.append({ #movimientos: la lista que esta vacia, append agregar un movimiento a la lista
    "tipo": "Ingreso", #tipo, si es ingreso o gasto
    "valor": ingresodineroLeona #guarda el dinero registrado
}) 

    print("Tu ingreso registrado:", ingresodineroLeona)
    print("Total de ingresos:", totalIngresos)


def registrarGasto():
    global totalGastos
    gastodineroLeona = float(input("Cuánto dinero gastaste :c ?: "))

    totalGastos = totalGastos + gastodineroLeona

    movimientos.append({
    "tipo": "Gasto",
    "valor": gastodineroLeona
})

    print("Tu gasto registrado:", gastodineroLeona)
    print("Total de gastos:", totalGastos)

def consultarSaldo():
    saldo = totalIngresos - totalGastos
    print("\n--- TU SALDO ---")
    print("Total de ingresos :D:", totalIngresos)
    print("Total de gastos :c : ", totalGastos)
    print("Saldo disponible:", saldo)
    
def verMovimientos():
    print("\n--- HISTORIAL DE MOVIMIENTOS ---")

    for movimiento in movimientos: #for recorre los movimientos guardados
        print("Tipo:", movimiento["tipo"])
        print("Valor:", movimiento["valor"])
        print("----------------------")


def iniciarapp():
    laBienvenida()
    while True:
        papoi = mostrarMenu()
        print("VALOR RECIBIDO:", repr(papoi))
        if papoi == "1":
            registrarIngreso()
        elif papoi == "2":
            registrarGasto()
        elif papoi == "3":
            consultarSaldo()
        elif papoi == "4":
            verMovimientos()
        elif papoi == "5":
            print("adios leona, vuelve pronto")
            break
        else:
            print("error")


if __name__ == "__main__":
    iniciarapp()
    