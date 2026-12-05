SOSPECHOSOS_CASOS = [
    [
        "1. Carlos, el vendedor",
        "2. Laura, la gerente",
        "3. Miguel, el guardia",
    ],
    [
        "1. Diego, el compañero de cuarto",
        "2. Elena, la profesora",
        "3. Raul, el mejor amigo",
    ],
    [
        "1. Dra. Ramirez, la investigadora",
        "2. Julian, el tecnico",
        "3. Sofia, la becaria",
    ],
]

PISTAS_CASOS = [
    [
        "- Las huellas de la vitrina son de alguien con llaves de la tienda",
        "- La camara de seguridad se apago 10 minutos",
        "- Laura tenia las llaves de la caja fuerte",
    ],
    [
        "- La mochila del estudiante sigue en su cuarto",
        "- Su celular tiene un mensaje sin enviar para Raul",
        "- Raul dijo que no lo veia desde hace una semana, "
        "pero lo vieron juntos ayer",
    ],
    [
        "- Los quimicos usados solo estan en el almacen de la Dra. Ramirez",
        "- La puerta no fue forzada",
        "- Alguien uso una tarjeta de acceso a las 3 a.m.",
    ],
]

CULPABLES = [2, 3, 1]


def mostrar_caso(titulo, descripcion):
    print("=" * 40)
    print(titulo.upper().center(40))
    print("=" * 40)
    print(descripcion)


def mostrar_acciones():
    print("Acciones disponibles:")
    print("1. Ver sospechosos")
    print("2. Ver pistas")
    print("3. Acusar a alguien")
    print("4. Regresar al menu")


def mostrar_sospechosos(caso):
    print("Sospechosos:")
    for sospechoso in SOSPECHOSOS_CASOS[caso - 1]:
        print(sospechoso)


def mostrar_pistas(caso):
    print("Pistas disponibles:")
    for pista in PISTAS_CASOS[caso - 1]:
        print(pista)


def numero_culpable(caso):
    return CULPABLES[caso - 1]


def investigar(caso):
    pistas_vistas = 0
    while True:
        mostrar_acciones()
        accion = int(input("Selecciona una accion: "))
        if accion == 1:
            mostrar_sospechosos(caso)
        elif accion == 2:
            mostrar_pistas(caso)
            pistas_vistas += 1
        elif accion == 3:
            mostrar_sospechosos(caso)
            acusado = int(input("¿A quien acusas? (numero): "))
            if acusado == numero_culpable(caso):
                puntos = 100 - (pistas_vistas * 10)
                if puntos < 0:
                    puntos = 0
                print("¡Caso resuelto!")
                print("Puntuacion obtenida:", puntos)
                archivo = open("puntuaciones.txt", "a", encoding="utf-8")
                archivo.write(
                    "Caso " + str(caso) + ": " + str(puntos) + "puntos\n"
                )
                archivo.close()
            else:
                print("Acusacion incorrecta")
                print(
                    "El verdadero culpable era el sospechoso numero",
                    numero_culpable(caso),
                )
            break
        elif accion == 4:
            break
        else:
            print("Opcion no valida")


print("CASOS SIN RESOLVER")
print("-------Menu de opciones-------")
print("----(Escribe tu respuesta)----")
print("1. Escoger un caso")
print("2. Salir")
while True:
    opcion = int(input("Ingrese una opcion: "))
    if opcion == 1:
        print("-------Casos disponibles-------")
        print("1. El robo del Reloj")
        print("2. La desaparicion del estudiante")
        print("3. El sabotaje del laboratorio")
        opcion = int(input("Escoge el caso que deseas resolver: "))
        if opcion == 1:
            mostrar_caso(
                "El robo del Reloj",
                "El reloj de la joyeria ha sido robado. "
                "Se sospecha que el ladron es un empleado de la tienda. "
                "Se han encontrado huellas dactilares en la vitrina donde "
                "estaba el reloj. ¿Quien es el culpable?",
            )
            investigar(1)
        elif opcion == 2:
            mostrar_caso(
                "La desaparicion del estudiante",
                "Un estudiante universitario ha desaparecido misteriosamente. "
                "Se han encontrado sus pertenencias en su habitacion, pero "
                "no hay senales de lucha. ¿Que pudo haber pasado?",
            )
            investigar(2)
        elif opcion == 3:
            mostrar_caso(
                "El sabotaje del laboratorio",
                "Un laboratorio de investigacion ha sido saboteado. "
                "Se han encontrado rastros de sustancias quimicas peligrosas "
                "y se sospecha que alguien con conocimientos en quimica esta "
                "detras del sabotaje. ¿Quien es el responsable?",
            )
            investigar(3)
        else:
            print("Opcion no valida")
        print("-------Menu de opciones-------")
        print("1. Escoger un caso")
        print("2. Salir")
    elif opcion == 2:
        print("Saliendo del programa...")
        break
    else:
        print("Opcion invalida. Por favor, ingrese una opcion valida.")