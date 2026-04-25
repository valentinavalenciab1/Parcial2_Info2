from archivos import ArchivoCSV, ArchivoMAT

def menu():
    while True:
        print("\nMenú:")
        print("1. Cargar archivo CSV")
        print("2. Cargar archivo MAT")
        print("3. Salir")
        
        op = input("Seleccione una opción: ")
        
        if op == "1":
            ruta_csv = input("Ingrese la ruta del archivo CSV: ")
            archivo = ArchivoCSV(ruta_csv)
            
            archivo.informacion()
            
            col_fecha = input("Columna de fecha: ")
            archivo.set_fecha_index(col_fecha)
            
            col = input(" Columna para graficar: ")
            archivo.graficos(col)
            
            col2 = input("Columna para operaciones: ")
            archivo.operaciones(col, col2)
            
            archivo.remuestreo(col)
            
        elif op == "2":
            ruta = input("Ingrese la ruta del archivo MAT: ")
            archivo = ArchivoMAT(ruta)
            
            archivo.mostrar_llaves()
            
            matriz = archivo.obtener_matriz()
            
            print("\n1. Sumar canales")
            print("2. Estadísticas")
            
            sub = input("Seleccione una opción: ")
            
            if sub == "1":
                c1 = int(input("Canal 1: "))
                c2 = int(input("Canal 2: "))
                c3 = int(input("Canal 3: "))
                inicio = int(input("Inicio: "))
                fin = int(input("Fin: "))
                
                archivo.sumar_canales(matriz, c1, c2, c3, inicio, fin)
                
            elif sub == "2":
                archivo.estadisticas(matriz)
                
        elif op == "3":
            print("Saliendo...")
            break
        