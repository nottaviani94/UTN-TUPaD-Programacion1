#Ejercicio1


nombre=input("Cliente: ")

while nombre.isalpha() == False:
    print("Error")
    nombre = input("Nombre: ")
    

    
cantidad=input("Cantidad de productos: ")

while cantidad.isdigit() == False or int(cantidad) <= 0:
    print("Error")
    cantidad = input("Cantidad: ")

cantidad = int(cantidad)


total_sin = 0
total_con = 0

for prod in range(cantidad):
    print("Producto", prod+1)

    precio = input("Precio: ")
    while precio.isdigit() == False or int(precio) <= 0:
        print("Error")
        precio = input("Precio: ")

    precio = int(precio)

    desc = input("¿Descuento? (s/n): ").lower()
    
    while desc != "s" and desc != "n": 
        print("Error")
        desc = input("¿Descuento? (s/n): ").lower()

    total_sin += precio

    if desc == "s":
        precio=precio * 0.9
        print(f"precio final unitario con descuento: ${precio:.2f}")
    else:
        print(f"precio final unitario: ${precio:.2f}")
    
    total_con += precio


ahorro=total_sin - total_con
promedio= total_con / cantidad

print("\n---RESULTADO FINAL---")
print(f"Total sin descuento: ${total_sin:.2f}")
print(f"Total con  descuento: ${total_con:.2f}")
print(f"Ahorro total: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


#Ejercicio2

usuario_correcto = "alumno"
clave_correcta = "python123"


intentos = 0
acceso = False

while intentos < 3 and acceso == False:
    print(f"Intento {intentos+1}/3")
    
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.")
        intentos += 1


if acceso == False:
    print("Cuenta bloqueada")
else:

    salir = False

    while salir == False:

        print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            print("Error: ingrese un número válido.")
            opcion = input("Opción: ")

        opcion = int(opcion)

        while opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            opcion = input("Opción: ")

            while opcion.isdigit() == False:
                print("Error: ingrese un número válido.")
                opcion = input("Opción: ")

            opcion = int(opcion)

#punto5
        if opcion == 1:
            print("Estado: Inscripto")

        elif opcion == 2:
            nueva = input("Nueva clave: ")
#cambio de clave
            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres.")
            else:
                confirmar = input("Confirmar clave: ")

                if nueva == confirmar:
                    clave_correcta = nueva
                    print("Clave cambiada correctamente.")
                else:
                    print("Error: no coinciden.")

        elif opcion == 3:
            print("Seguí asi, vas muy bien!")

        elif opcion == 4:
            salir = True
            print("Saliendo del sistema...")
            

#Ejercicio3

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

nombre = input("Nombre del operador: ")

while nombre.isalpha() == False:
    print("Error: solo letras")
    nombre = input("Nombre del operador: ")

salir = False

while salir == False:

    print("\n1 Reservar turno")
    print("2 Cancelar turno")
    print("3 Ver agenda del día")
    print("4 Ver resumen")
    print("5 Cerrar sistema")

    opcion = input("Opción: ")

    while opcion.isdigit() == False:
        print("Error: ingrese número")
        opcion = input("Opción: ")

    opcion = int(opcion)

    if opcion == 1:

        dia = input("1 Lunes / 2 Martes: ")

        while dia.isdigit() == False:
            dia = input("1 Lunes / 2 Martes: ")

        paciente = input("Nombre paciente: ")

        while paciente.isalpha() == False:
            paciente = input("Nombre paciente: ")

        if dia == "1":

            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Paciente ya tiene turno")

            elif lunes1 == "":
                lunes1 = paciente
            elif lunes2 == "":
                lunes2 = paciente
            elif lunes3 == "":
                lunes3 = paciente
            elif lunes4 == "":
                lunes4 = paciente
            else:
                print("No hay turnos disponibles")

        elif dia == "2":

            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Paciente ya tiene turno")

            elif martes1 == "":
                martes1 = paciente
            elif martes2 == "":
                martes2 = paciente
            elif martes3 == "":
                martes3 = paciente
            else:
                print("No hay turnos disponibles")

    elif opcion == 2:

        dia = input("1 Lunes / 2 Martes: ")
        paciente = input("Nombre paciente: ")

        if dia == "1":

            if lunes1 == paciente:
                lunes1 = ""
            elif lunes2 == paciente:
                lunes2 = ""
            elif lunes3 == paciente:
                lunes3 = ""
            elif lunes4 == paciente:
                lunes4 = ""
            else:
                print("Paciente no encontrado")

        elif dia == "2":

            if martes1 == paciente:
                martes1 = ""
            elif martes2 == paciente:
                martes2 = ""
            elif martes3 == paciente:
                martes3 = ""
            else:
                print("Paciente no encontrado")

    elif opcion == 3:

        dia = input("1 Lunes / 2 Martes: ")

        if dia == "1":

            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")

        elif dia == "2":

            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == 4:

        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes2 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes3 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes4 != "":
            ocupados_lunes = ocupados_lunes + 1

        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes = ocupados_martes + 1
        if martes2 != "":
            ocupados_martes = ocupados_martes + 1
        if martes3 != "":
            ocupados_martes = ocupados_martes + 1

        print("Lunes ocupados:", ocupados_lunes, "libres:", 4 - ocupados_lunes)
        print("Martes ocupados:", ocupados_martes, "libres:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate")

    elif opcion == 5:
        salir = True


#Ejercicio4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

intentos_forzar = 0

nombre = input("Nombre del agente: ")

while nombre.isalpha() == False:
    print("Error: solo letras")
    nombre = input("Nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and alarma == False:

    print("\nEnergia:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)

    print("1 Forzar cerradura")
    print("2 Hackear panel")
    print("3 Descansar")

    opcion = input("Opción: ")

    while opcion.isdigit() == False:
        print("Error: ingrese número")
        opcion = input("Opción: ")

    opcion = int(opcion)

    if opcion == 1:

        intentos_forzar = intentos_forzar + 1

        energia = energia - 20
        tiempo = tiempo - 2

        if intentos_forzar == 3:
            alarma = True
            print("La cerradura se trabó. Alarma activada")

        else:

            if energia < 40:

                riesgo = input("Elige número 1 a 3: ")

                while riesgo.isdigit() == False:
                    riesgo = input("Elige número 1 a 3: ")

                if riesgo == "3":
                    alarma = True
                    print("Activaste la alarma")

            if alarma == False:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Abriste una cerradura")

    elif opcion == 2:

        intentos_forzar = 0

        energia = energia - 10
        tiempo = tiempo - 3

        print("Hackeando...")

        for apert in range(4):
            print("Paso", apert + 1)
            codigo_parcial = codigo_parcial + "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas = cerraduras_abiertas + 1
            print("El sistema abrió una cerradura")

    elif opcion == 3:

        intentos_forzar = 0

        energia = energia + 15
        tiempo = tiempo - 1

        if energia > 100:
            energia = 100

        if alarma == True:
            energia = energia - 10

        print("Descansaste")

if cerraduras_abiertas == 3:
    print("VICTORIA: abriste la bóveda")

elif energia <= 0 or tiempo <= 0:
    print("DERROTA")

elif alarma == True and tiempo <= 3:
    print("DERROTA: sistema bloqueado")


#Ejercicio5

print("=== ARENA DEL GLADIADOR ===")

nombre = input("Nombre del gladiador: ")

while nombre.isalpha() == False:
    print("Error: solo letras")
    nombre = input("Nombre del gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3

ataque_jugador = 15
ataque_enemigo = 12

juego = True   # boolean

while juego == True and vida_jugador > 0 and vida_enemigo > 0:

    print("\n", nombre, "HP:", vida_jugador)
    print("Enemigo HP:", vida_enemigo)
    print("Pociones:", pociones)

    print("1 Ataque pesado")
    print("2 Rafaga veloz")
    print("3 Curar")

    opcion = input("Opción: ")

    while opcion.isdigit() == False:
        print("Error: ingrese número")
        opcion = input("Opción: ")

    opcion = int(opcion)

    while opcion < 1 or opcion > 3:
        print("Error: opción inválida")
        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            opcion = input("Opción: ")

        opcion = int(opcion)

    if opcion == 1:

        daño = ataque_jugador

        if vida_enemigo < 20:
            daño = ataque_jugador * 1.5
            print("Golpe crítico")

        vida_enemigo = vida_enemigo - daño
        print("Hiciste", daño, "de daño")

    elif opcion == 2:

        print("Ráfaga de golpes")

        for i in range(3):
            vida_enemigo = vida_enemigo - 5
            print("Golpe de 5 daño")

    elif opcion == 3:

        if pociones > 0:
            vida_jugador = vida_jugador + 30
            pociones = pociones - 1
            print("Te curaste 30")
        else:
            print("No quedan pociones")

    if vida_enemigo > 0:
        vida_jugador = vida_jugador - ataque_enemigo
        print("El enemigo atacó por 12")

if vida_jugador > 0:
    print("VICTORIA", nombre)
else:
    print("DERROTA")


