

filas = 8
columnas =  10
letras_columnas = ["A","B","C","D","E","F","G","H","I","J"]

sala = [["o"for j in range(columnas)]for i in range(filas)]

def mostrar_sala():
    print("\n=======Sala de cine=======")

    print(" ",end=" ")
    for letras in letras_columnas:
        print(f"{letras:2}", end=" ")
    print()

    for i in range(filas):
        print(i+1, end=" ")
        for j in range(columnas):
            print(f"{sala[i][j]:2}", end=" ")
        print()

def reservar_asiento():
    fila = int(input("Ingrese la fila (1-8): ")) - 1
    columna_letra = input("Ingrese la columna (A-J): ").upper()

    if columna_letra not in letras_columnas:
        print("Columna inválida")
        return

    columna = letras_columnas.index(columna_letra)

    if sala[fila][columna] == "X":
        print("Ese asiento ya está ocupado")
    else:
        sala[fila][columna] = "X"
        print("Asiento reservado")

def asientos_disponible():
    libres = 0
    for filas in sala:
        libres += filas.count("o")
    print("Asientos disponible ",libres )


ejecuntando = True

while ejecuntando:

    print("""
        \n========= Menu ========= 
        1. Ver sala
        2. Reservar asiento
        3. Ver asientos disponible 
        4. Salir
        """)

    opcion = input("Que opcion deseas realizar: ")
    if opcion == "":
        print("La opcion es invalida, Vuelva a intentar")

    if opcion == "1":
        mostrar_sala()

    if opcion == "2":
        reservar_asiento()

    if opcion == "3":
        asientos_disponible()

    if opcion == "4":
        ejecuntando = False
        print("Sistema Finalizado")
