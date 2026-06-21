# Reto 05
# Arturo Najar Alarcón
# Problema:
# Una fintech quiere un programa sencillo en Python que evalúe solicitudes de crédito personal.
# La ejecución del programa debe de ser en consola.

# LA CONSIGNA ES LA SIGUIENTE

# Contexto del Problema:
# Programa en consola para que un analista evalúe solicitudes de crédito.
# El sistema calcula la viabilidad, clasifica el nivel de riesgo (Bajo, Medio, Alto) y emite un dictamen automático: 
# "Aprobado", "Aprobado con monto reducido" o "Rechazado".

# Datos de Entrada Requeridos:
# Nombre, Edad, Ingreso mensual neto, Pago mensual de deudas actuales.
# Monto solicitado, Plazo (meses), Puntaje crediticio (0-100), Pagos atrasados.
# Aval o garantía (variable condicional adicional).

# Cálculos Internos Base:
# Cuota aproximada = (Monto solicitado / Plazo en meses) * 1.1
# Deuda total mensual = Deudas actuales + Cuota aproximada
# Proporción de deuda = Deuda total mensual / Ingreso mensual
#
# Valores de Referencia y Límites:
# Edad permitida: 21 a 70 años.
# Puntaje mínimo: 50 puntos.
# Pagos atrasados máximos permitidos: 3.
# Proporción máxima de deuda aceptable: 40% (0.4).
#
# Reglas de Decisión Lógica:
# 1. Rechazo Automático (Riesgo Alto): Falla en los límites de edad, 
#    puntaje menor a 50, más de 3 atrasos, o proporción de deuda mayor al 60%.
#
# 2. Aprobación Completa (Riesgo Bajo): Proporción de deuda <= 35%, 
#    puntaje >= 80, y 1 o ningún pago atrasado.
#
# 3. Aprobación Reducida al 70% (Riesgo Medio): Puntaje >= 60 y proporción 
#    de deuda entre 35% y 50%. Se recalcula con el 70% del monto solicitado; 
#    si la nueva proporción baja a <= 40%, se aprueba. Si no, se rechaza.
#
# 4. Excepción por Aval (Riesgo Medio): Si el puntaje es bajo (45 a 49) 
#    pero tiene Aval y una proporción de deuda <= 35%, se aprueba al 70%.
#
# Requerimientos de Salida y Ciclos:
# - Uso de bucle (while/for) para evaluar múltiples solicitudes sin salir.
# - Impresión de un reporte final por cliente con desglose de datos.

print("EVALUACIÓN DE CRÉDITOS FINTECH")
# CADA PRINT() VACÍO ES PARA DEJAR UN ESPACIO Y NO AMONTONAR EL TEXTO AL LEERSE EN LA CONSOLA.
print()

# PREGUNTA INICIAL CON BUCLE "WHILE"
# Pedimos el número de expedientes a evaluar desde el principio
# El programa detecta errores en los "inputs" y repite la pregunta en caso de ser necesario
while True:
    try:
        cantidad_clientes = int(input("¿Cuántas solicitudes de crédito deseas evaluar hoy?: "))
        if cantidad_clientes > 0:
            print()
            break
        else:
            print("Introduce un número mayor a 0.\n")
    except ValueError:
        print("Introduce un número válido.\n")

# BUCLE UTILIZANDO "FOR" PARA REPETIR EL PROCESO LA "cantidad_clientes".
# El bucle se puede entender como:
# Para cada "expediente" en la "cantidad de clientes".
for expediente in range(cantidad_clientes):

    # Se imprime un mensaje indicando el número de expediente en curso.
    print(f"..... EVALUANDO EXPEDIENTE {expediente + 1} DE {cantidad_clientes} .....")
    print()

    # VARIABLES QUE SE IMPRIMEN EN CADA REPORTE.
    # Las variables comienzan con el valor de "NO APLICABLE"
    # Esto en caso que haya un rechazo inmediato
    # Ya sea rechazo por edad, por ingreso, etc...

    fecha_reporte = "NO APLICABLE"
    nombre = "NO APLICABLE"
    nombre_pila = ""
    honorifico = ""
    edad = "NO APLICABLE"
    ingreso_mensual = "NO APLICABLE"
    monto_solicitado = "NO APLICABLE"
    plazo_meses = "NO APLICABLE"
    proporcion_deuda = "NO APLICABLE"
    puntaje_credito = 0
    pagos_atrasados = "NO APLICABLE"
    tiene_aval = "NO APLICABLE"

    decision = ""
    riesgo = ""
    monto_final_aprobado = 0.0
    explicacion = ""
    
    rechazado = False 

    # FECHA
    while True:
        print("Ingresa la fecha en formato dd/mm/aaaa")
        fecha_correcta = False
        
        try:
            dia = int(input("Día: "))
            if dia < 1 or dia > 31:
                print("Introduce un número válido\n")
            else:
                try:
                    mes = int(input("Mes: "))
                    if mes < 1 or mes > 12:
                        print("Introduce un número válido\n")
                    elif (mes == 4 or mes == 6 or mes == 9 or mes == 11) and dia > 30:
                        print("Mes no válido para el día indicado.\n")
                    elif mes == 2 and dia > 29:
                        print("Mes no válido para el día indicado.\n")
                    else:
                        try:
                            año = int(input("Año: "))
                            # EN CASO DE DETECTAR AÑO BISIESTO
                            if dia == 29 and mes == 2:
                                if (año % 400 == 0) or (año % 4 == 0 and año % 100 != 0):
                                    fecha_correcta = True 
                                else:
                                    print("El año no corresponde a un año bisiesto.\n")
                            else:
                                # SI NO DETECTA UN 29 DE FEBRERO, SE DA COMO VÁLIDA LA FECHA
                                fecha_correcta = True
                        # CIERRE DE AÑO
                        except ValueError:
                            print("Introduce un número válido\n")
                # CIERRE DE MES
                except ValueError:
                    print("Introduce un número válido\n")
        # CIERRE DEL DÍA
        except ValueError:
            print("Introduce un número válido\n")
        # Formato de fecha para el reporte.
        if fecha_correcta == True:
            fecha_reporte = f"{dia:02d}/{mes:02d}/{año}"
            print()
            break

    # DATOS BÁSICOS DEL CLIENTE
    
    # NOMBRE
    # Convierte cada letra del nombre ingresado con mayúsculas en cada inicial.
    # En caso de detectar un nombre vacío o error, repite la pregunta.
    while True:
        try:
            nombre = input("Ingrese nombre(s) y apellidos del cliente: ").title()
            # Error encontrado, si se introducía un nombre con varios espacios "      " marcaba error.
            # Para solucionar esto se agrega un .strip()
            if nombre.strip() == "":
                print("Introduce un nombre válido\n")
            else:
                nombre_lista = nombre.split()
                nombre_pila = nombre_lista[0]
                print()
                break
        except ValueError:
            print("Introduce un nombre válido\n")

    # SEXO
    # Esta pregunta asigna la variable "honorifico", que asigna Sr. o Sra.
    while True:
        try:
            sexo = input("Ingrese el sexo del cliente \n a) Hombre \n b) Mujer \n respuesta: ").lower()
            if sexo == "":
                print("Introduce un inciso válido\n")
            else:
                if sexo == "a":
                    honorifico = "Sr."
                if sexo == "b":
                    honorifico = "Sra."
                print()
                break
        except ValueError:
            print("Introduce un inciso válido\n")

    # EDAD
    # Si el cliente no tiene entre 21 y 70 años se rechaza automáticamente
    # Si el cliente es rechazado, se rellenan los datos no ingresados como "NO APLICA"
    while True:
        try:
            edad = int(input("Ingrese la edad del cliente (en años): "))
            print()
            break
        except ValueError:
            print("Introduce una edad válida\n")

    if edad < 21 or edad > 70:
        decision = "Crédito rechazado"
        riesgo = "Alto"
        explicacion = "La edad del cliente no se encuentra en el rango permitido (21 a 70 años)."
        rechazado = True

    # En caso de que el cliente pase el filtro de edad:

    # INGRESOS Y DEUDAS
    # Zona de trabajo (para asignar salario mínimo)
    if not rechazado:
        while True:
            try:
                zona = input("Ingrese la zona en la que trabaja el cliente colocar a o b: \n a) Frontera norte \n b) Resto del país \n respuesta: ").lower()
                if zona == "a":
                    salario_minimo = 13409.80
                elif zona == "b":
                    salario_minimo = 9582.47
                else:
                    print("Introduce a o b válido\n")
                    continue
                print()
                break
            except ValueError:
                print("Introduce a o b válido\n")

        # Pregunta por el salario
        while True:
            try:
                ingreso_mensual = float(input("Coloque el ingreso mensual neto del cliente: $"))
                if ingreso_mensual < salario_minimo:
                    print("Lo sentimos, no puede solicitar un crédito con ingresos menores al salario mínimo.\n")
                    # Si los ingresos son menores al salario mínimo cambia las siguientes variables del reporte y lo imprime.
                    decision = "Crédito rechazado"
                    riesgo = "Alto"
                    explicacion = "Ingreso mensual inferior al salario mínimo legal permitido."
                    rechazado = True
                    break
                else:
                    print()
                    break
            except ValueError:
                print("Introduce una cantidad válida\n")

    # De pasar el filtro de salario, pregunta sobre deudas.
    if not rechazado:
        while True:
            try:
                pagos_deudas_actuales = float(input("Ingrese el pago mensual total de deudas actuales: $"))
                print()
                break
            except ValueError:
                print("Introduce una cantidad válida\n")

        # Calculo de límite de crédito
        capacidad_mensual_libre = (ingreso_mensual * 0.4) - pagos_deudas_actuales
        
        # En caso que las deudas superen los ingresos o estos queden en 0.
        if capacidad_mensual_libre <= 0:
            print("Su nivel de endeudamiento actual ya está al límite permitido.")
            decision = "Crédito rechazado"
            riesgo = "Alto"
            explicacion = "El nivel de deudas actuales supera o iguala la capacidad de pago permitida."
            rechazado = True
        else:
            # Recomienda un máximo de prestamo que se pueda solicitar. 
            monto_maximo = capacidad_mensual_libre * 36
            print(f"Según sus ingresos y deudas, el monto máximo que puede solicitar es de ${monto_maximo:,.2f}")

        # Se deberá respetar este límite. El monto solicitado debe de ser menor a este máximo.
        if not rechazado:
            while True:
                try:
                    monto_solicitado = float(input(f"Ingrese el monto de crédito solicitado (no mayor a ${monto_maximo:,.2f}): $"))
                    if monto_solicitado > monto_maximo:
                        print("Introduce una cantidad dentro del límite\n")
                    elif monto_solicitado <= 0:
                        print("Introduce un número válido\n")
                    else:
                        print()
                        break
                except ValueError:
                    print("Introduce un número válido\n")

        # Se le pregunta al cliente en cuántos meses saldaría su crédito.
        if not rechazado:
            while True:
                try:
                    plazo_meses = int(input("Ingrese el plazo del crédito en meses: "))
                    if plazo_meses <= 0:
                        print("El plazo debe ser mayor a 0 meses\n")
                    else:
                        print()
                        break
                except ValueError:
                    print("Introduce un número válido\n")

        # Rechaza automáticamente si la deuda supera el 60% de sus deudas actuales mas la cuota.
        # Se considera un margen del 10%
        if not rechazado:
            cuota_aproximada = (monto_solicitado / plazo_meses) * 1.1
            deuda_total_mensual = pagos_deudas_actuales + cuota_aproximada
            proporcion_deuda = deuda_total_mensual / ingreso_mensual

            if proporcion_deuda > 0.6:
                decision = "Crédito rechazado"
                riesgo = "Alto"
                explicacion = "La proporción de deuda inicial supera el límite crítico del 60%."
                rechazado = True

    # CUESTIONARIO CREDITICIO
    # Estas preguntas deberán ser respondidas por el cliente con ayuda del analista.
    # Esta primera pregunta es para validar que el cliente responderá con la verdad.
    if not rechazado:
        while True:
            continuar = input( f"A continuación, se realizarán una serie de preguntas para asignarle un puntaje crediticio\n"
                f"Al continuar con el proceso, asegura que todas sus respuestas son verdaderas y sujetas a revisión\n"
                f"¿Desea continuar?:\n a) Sí\n b) No\n respuesta: ").lower()
            if continuar == "a":
                break
            elif continuar == "b":
                # En lugar de exit(), lo forzamos al final del programa marcándolo rechazado por cancelación
                decision = "Cancelado"
                riesgo = "N/A"
                explicacion = "El cliente decidió no continuar con el cuestionario."
                rechazado = True
                break
            else:
                print("Error en la captura de datos.\n")
        print()

    # Si el cliente decidió continuar, se ejecuta la lista de preguntas.
    if not rechazado:
        
        # Guardamos las preguntas en una lista, usando f-strings.
        # Para mayor personalización del sistema, las preguntas usan las variables "honorifico" y "nombre de pila".
        # El honorífico se asignó con el sexo del cliente.
        # El nombre de pila es igual al primer nombre ingresado en el sistema.
        preguntas_cuestionario = [
            f"DEPENDIENTES\n{honorifico} {nombre_pila}, ¿Cuántas personas dependen directamente de sus ingresos?\na) Sólo yo\nb) 1 a 2 personas\nc) 3 a 4 personas\nd) 5 o más personas\nrespuesta: ",
            f"COMPORTAMIENTO DE PAGO\n{honorifico} {nombre_pila}, ¿Cómo suele pagar sus tarjetas de crédito anuales?\na) Pago total mensual\nb) Más del mínimo requerido\nc) Sólo lo mínimo\nd) Suelo tener atrasos\nrespuesta: ",
            f"AHORRO\n{honorifico} {nombre_pila}, ¿Qué porcentaje tiene ahorrado para enganche?\na) Más del 20%\nb) Entre 10% y 20%\nc) Menos del 10%\nd) Nada\nrespuesta: ",
            f"ESTABILIDAD LABORAL\n{honorifico} {nombre_pila}, ¿Tiempo en su empleo?\na) Más de 5 años\nb) 2 a 5 años\nc) 6 meses a 2 años\nd) Menos de 6 meses\nrespuesta: ",
            f"DEUDAS\n{honorifico} {nombre_pila}, ¿Porcentaje destinado a pagar otras deudas?\na) Menos del 10%\nb) 11% al 20%\nc) 21% al 40%\nd) Más del 40%\nrespuesta: ",
            f"FORMALIDAD\n{honorifico} {nombre_pila}, ¿Cómo comprueba ingresos?\na) Recibos nómina\nb) Mixtos\nc) Negocio propio (con impuestos)\nd) Efectivo\nrespuesta: ",
            f"AHORRO EMERGENCIAS\n{honorifico} {nombre_pila}, ¿Meses que podría cubrir con ahorros?\na) Más de 6\nb) 3 a 6\nc) 1 a 2\nd) Vivo al día\nrespuesta: ",
            f"EXPERIENCIA CREDITICIA\n{honorifico} {nombre_pila}, ¿Crédito más grande manejado?\na) Hipoteca/Auto\nb) Personales grandes\nc) Tarjetas\nd) Ninguno\nrespuesta: ",
            f"PROPÓSITO DEL CRÉDITO\n{honorifico} {nombre_pila}, ¿Cuál será el destino principal de este préstamo personal?\na) Inversión en negocio o educación\nb) Remodelación o gastos médicos\nc) Consolidar otras deudas\nd) Pagar vacaciones o eventos sociales\nrespuesta: ",
            f"ESTABILIDAD DE VIVIENDA\n{honorifico} {nombre_pila}, ¿Cuál es su situación actual de vivienda?\na) Casa propia totalmente pagada\nb) Casa propia (pagando hipoteca)\nc) Rentando el mismo lugar por más de 2 años\nd) Rentando menos de 2 años o vive con familiares\nrespuesta: "
        ]

        # Bucle for que iterará sobre cada pregunta de la lista
        # Este loop se puede interpretar de la siguiente manera:
        # Por cada "pregunta" de cada elemento de la lista de "preguntas_cuestionario"
        for pregunta in preguntas_cuestionario:
            while True:
                respuesta = input(pregunta).lower()
                if respuesta == "a": 
                    puntaje_credito += 4
                    break
                elif respuesta == "b": 
                    puntaje_credito += 3
                    break
                elif respuesta == "c": 
                    puntaje_credito += 2
                    break
                elif respuesta == "d": 
                    puntaje_credito += 1
                    break
                else: 
                    print("Error en la captura de datos.\n")
            print()

        # Conversión a base 100 para sacar el puntaje final
        # Teniendo en cuenta un puntaje máximo original de 40
        puntaje_credito = int(puntaje_credito * 2.5) 
        print(f"{honorifico} {nombre_pila}, su calificación crediticia es de: {puntaje_credito}/100")

        # FILTRO DE PUNTAJE
        if puntaje_credito < 50:
            decision = "Crédito rechazado"
            riesgo = "Alto"
            explicacion = "El puntaje crediticio es menor al mínimo aceptable (50)."
            rechazado = True

    # PREGUNTAS FINALES
    if not rechazado:
        while True:
            try:
                pagos_atrasados = int(input("Ingrese el número de pagos atrasados en el último año: "))
                if pagos_atrasados < 0:
                    print("Introduce un número válido\n")
                else:
                    print()
                    break
            except ValueError:
                print("Introduce un número válido\n")
        
        # FILTRO DE PAGOS ATRASADOS
        if pagos_atrasados > 3:
            decision = "Crédito rechazado"
            riesgo = "Alto"
            explicacion = "El número de pagos atrasados excede el máximo permitido de 3."
            rechazado = True

    if not rechazado:
        while True:
            tiene_aval = input("¿El cliente cuenta con aval o garantía? (si/no): ").lower()
            if tiene_aval == "si" or tiene_aval == "no":
                print()
                break
            else:
                print("Introduce si o no \n")

        # REGLAS FINALES DE APROBACIÓN
        # Resultados que se dan conforme al ejercicio
        
        if proporcion_deuda <= 0.35 and puntaje_credito >= 80 and pagos_atrasados <= 1:
            decision = "Crédito aprobado por el monto completo"
            riesgo = "Bajo"
            monto_final_aprobado = monto_solicitado
            explicacion = "Excelente puntaje, bajo endeudamiento y un historial limpio."

        elif puntaje_credito >= 60 and proporcion_deuda <= 0.5:
            monto_final_aprobado = monto_solicitado * 0.7
            cuota_aproximada_reducida = (monto_final_aprobado / plazo_meses) * 1.1
            deuda_total_mensual_reducida = pagos_deudas_actuales + cuota_aproximada_reducida
            proporcion_deuda_reducida = deuda_total_mensual_reducida / ingreso_mensual
            
            if proporcion_deuda_reducida <= 0.4:
                decision = "Crédito aprobado con monto reducido"
                riesgo = "Medio"
                explicacion = "Se aprobó el 70% del monto solicitado para ajustar la proporción de deuda."
            else:
                decision = "Crédito rechazado"
                riesgo = "Alto"
                monto_final_aprobado = 0.0
                explicacion = "Incluso reduciendo el monto al 70%, la proporción de deudas es mayor a 0.4."

        elif puntaje_credito >= 45 and puntaje_credito <= 49 and tiene_aval == "si" and proporcion_deuda <= 0.35:
            decision = "Crédito aprobado con monto reducido por contar con aval"
            riesgo = "Medio"
            monto_final_aprobado = monto_solicitado * 0.7
            explicacion = "Se aprueba el 70% del monto gracias al respaldo de su aval."

        else:
            decision = "Crédito rechazado"
            riesgo = "Alto"
            monto_final_aprobado = 0.0
            explicacion = "El perfil no cumple con los criterios de aprobación."


    # GENERACIÓN DE REPORTE COMO VARIABLE
    # Transformación de todas las variables en formato "string" para evitar errores al generar el reporte.
    # Aquí me falló varias veces hasta que investigué esta solución.
    str_ingreso = f"${ingreso_mensual:,.2f}" if isinstance(ingreso_mensual, float) else ingreso_mensual
    str_monto = f"${monto_solicitado:,.2f}" if isinstance(monto_solicitado, float) else monto_solicitado
    str_plazo = f"{plazo_meses} meses" if isinstance(plazo_meses, int) else plazo_meses
    str_prop = f"{proporcion_deuda * 100:.2f}%" if isinstance(proporcion_deuda, float) else proporcion_deuda

    reporte_final = (
        f"...........RESUMEN DE DICTAMEN........... \n"
        f"          Fecha: {fecha_reporte}  \n\n"
        f"Nombre del cliente: {nombre}\n"
        f"Edad: {edad} años\n"
        f"Ingreso Mensual: {str_ingreso}\n"
        f"Monto Solicitado: {str_monto} a un plazo de: {str_plazo}\n"
        f"Proporción Deuda/Ingreso: {str_prop}\n\n"
        f"Decisión final: {decision}\n"
    )
    
    if monto_final_aprobado > 0:
        reporte_final += f"Monto aprobado final: ${monto_final_aprobado:,.2f}\n"
        
    reporte_final += (
        f"Nivel de riesgo: {riesgo}\n"
        f"Motivo: {explicacion}\n\n"
    )

    print(reporte_final)

# MENSAJE FINAL UNA VEZ TERMINADOS TODOS LOS REGISTROS
print("SALIENDO DEL SISTEMA FINTECH. GRACIAS POR SU ATENCIÓN.")
