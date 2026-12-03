# Una tupla (tuple) es una estructura de datos que permite almacenar varios valores dentro de una sola variable.
# numeros_tupla = (10, 20, 30) 
# En una tupla no puedes modificar sus valores.
#puedes acceder a los valores mediante índices, igual que en una lista
#El desempaquetado (tuple unpacking) consiste en tomar los valores almacenados dentro de una tupla y asignarlos a diferentes variables.
#datos = (100, 200, 300)
#a, b, c = datos
#cuando  return devuelve varios valores separados por comas, Python los empaqueta en una tupla..

movimientos=[]
def solicitardatos(tipo):

    if tipo == "ingreso":
        mensaje_descripcion = "Describa su ingreso: "
        mensaje_cantidad = "Diga la cantidad que desea ingresar: "

    elif tipo == "gasto":
        mensaje_descripcion = "Describa su gasto: "
        mensaje_cantidad = "Diga la cantidad que desea gastar: "

    else:
        raise ValueError("Tipo de movimiento no válido.") #provocamos una excepcion manualmente.

    descripcion_valida = False
    while not descripcion_valida:
        descripcion = input(mensaje_descripcion).strip()

        if not descripcion:
            print("Diga una descripción válida.")
        else:
            descripcion_valida = True

    valor_valido = False
    while not valor_valido:
        try:
            cantidad = float(input(mensaje_cantidad))

            if cantidad <= 0:
                print("Agregue un número válido.")
            else:
                valor_valido = True

        except ValueError:
            print("Diga una cantidad válida.")

    categoria_valida = False
    while not categoria_valida:
        categoria = input("Diga la categoría: ").strip()

        if not categoria:
            print("Diga una categoría válida.")
        else:
            categoria_valida = True

    return descripcion, cantidad, categoria



def registraringresos(movimientos):
    tipo="ingreso"
    descripcion,cantidad,categoria=solicitardatos(tipo)
    
    movimiento = {
        "descripcion": descripcion,
        "cantidad": cantidad,
        "categoria": categoria,
        "tipo": tipo
    }
    movimientos.append(movimiento)
    return ("Se ha registrado correctamente.")
    
def registrargastos(movimientos):
    tipo ="gasto"
    descripcion,cantidad,categoria=solicitardatos(tipo)
    
    
    movimiento = {
        "descripcion":descripcion,
        "cantidad": cantidad,
        "categoria": categoria,
        "tipo": tipo
    }
    movimientos.append(movimiento)
    return ("Se ha registrado correctamente.")

def mostrarhistorial(movimientos):
    if not movimientos:
        print("No hay movimientos registrados")
    else:
        for movimiento in movimientos:
            print(f"descripcion: {movimiento['descripcion']}\n" )
            print(f"cantidad: {movimiento['cantidad']}\n" )
            print(f"categoria: {movimiento['categoria']}\n" )
            print(f"tipo: {movimiento['tipo']}\n" )

def calcularingresosgastos(movimientos):
    total_ingresos=0
    total_gastos=0
    for movimiento in movimientos:
        if  movimiento['tipo'] == 'ingreso':
            total_ingresos+=movimiento['cantidad']
        elif movimiento['tipo'] == 'gasto':
            total_gastos+=movimiento['cantidad']
    return total_ingresos,total_gastos

def calcularbalance(movimientos):
    ingresos,gastos=calcularingresosgastos(movimientos) #desempaqutado de tupla en calcularingresosgastos.
    balance=ingresos-gastos
    return balance

def buscarmovimientos_categoria(movimientos):
    if not movimientos:
        print("No hay movimientos registrados.")
        return
    encontrado=False
    categoria_vacia = False
    while not categoria_vacia:
        categoria_busqueda = input("¿Qué categoría deseas buscar?: ")
        categoria_busqueda = categoria_busqueda.strip().lower()
        if not categoria_busqueda:
            print("ingrese una categoria valida.")
        else:
            categoria_vacia=True
    for movimiento in movimientos:
        if categoria_busqueda == movimiento["categoria"].strip().lower():
            print(movimiento)
            encontrado=True
    if not encontrado: 
        print("No se encontraron movimientos.")




opcion=0
while opcion != 7:
    print("\n===== GESTOR DE GASTOS PERSONALES =====\n"
    "1. Registrar ingreso\n"
    "2. Registrar gasto\n"
    "3. Mostrar historial de movimientos\n"
    "4. Calcular total de ingresos y gastos\n"
    "5. Consultar balance\n"
    "6. Buscar movimientos por categoría\n"
    "7. Salir")
    try:
        opcion=int(input("Seleccione una opción: "))
    except ValueError:
        print("Seleccione una opcion válida.")
        opcion=0
    else:
        match opcion:
            case 1:
                resultado=registraringresos(movimientos)
                print(resultado)

            case 2:
                resultado_gasto=registrargastos(movimientos)
                print(resultado_gasto)
            case 3:
                mostrarhistorial(movimientos)
            case 4:
                resultado_calcular=calcularingresosgastos(movimientos)
                print(resultado_calcular)
            case 5:
                balance=calcularbalance(movimientos)
                print(balance)
            case 6:
                buscarmovimientos_categoria(movimientos)
            case 7:
                print("Gracias por usar el gestor de gastos.")
            case _:
                print("Opción no válida.")
