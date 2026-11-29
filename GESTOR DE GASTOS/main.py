movimientos=[]

def registraringresos(movimientos):
    descripcion= input("Describa su ingreso: ")
    valor_valido=False
    while not valor_valido:
        try:
            cantidad=float(input("Diga la cantidad que desea ingresar: "))
            if cantidad <=0:
                print("Agregue un numero valido")
            else:
                valor_valido=True
        except ValueError:
            valor_valido=False
            print("Diga una cantidad valida.")
    tipo="ingreso"
    categoria=input("Diga la categoria: ")
    movimiento = {
        "descripcion": descripcion,
        "cantidad": cantidad,
        "categoria": categoria,
        "tipo": tipo
    }
    movimientos.append(movimiento)
    return movimiento
def registrargastos(movimientos):
    descripcion= input("Describa su gasto: ")
    valor_valido=False
    while not valor_valido:
        try:
            cantidad=float(input("Diga la cantidad que gastó: "))
            if cantidad <=0:
                print("Agregue un numero válido")
            else:
                valor_valido=True
        except ValueError:
            valor_valido=False
            print("Agregue una cantidad válida")
    tipo ="gasto"
    categoria=input("Diga la categoria: ")
    movimiento = {
        "descripcion":descripcion,
        "cantidad": cantidad,
        "categoria": categoria,
        "tipo": tipo
    }
    movimientos.append(movimiento)
    return movimiento

def mostrarhistorial(movimientos):
    if not movimientos:
        print("No hay movimientos registrados")
    else:
        for movimiento in movimientos:
            print(f"descripcion: {movimiento['descripcion']}\n" )
            print(f"cantidad: {movimiento['cantidad']}\n" )
            print(f"categoria: {movimiento['categoria']}\n" )
            print(f"tipo: {movimiento['tipo']}\n" )

resultado=registraringresos(movimientos)
print(resultado)
resultado_gasto=registrargastos(movimientos)
print(resultado_gasto)
resultado_historial=mostrarhistorial(movimientos)
