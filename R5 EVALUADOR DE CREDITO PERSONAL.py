# Programa para evaluar si una persona puede recibir un credito personal o no para una fintech
print()
print("BIENVENIDO AL SISTEMA DE EVALUACION DE CREDITOS PERSONALES")
print("------------------------------------------------")

# Preguntar si quiere evaluar otro cliente
seguir = "s"
while seguir == "s":

    print()
    # === DATOS DEL CLIENTE ===
    nombre = input("Nombre del cliente: ")
    edad = int(input("Edad (en años): "))
    ingreso = float(input("Ingreso mensual neto: "))
    deudas_actuales = float(input("Pago mensual de deudas actuales (tarjetas, otros creditos, etc.): "))
    monto_solicitado = float(input("Monto del credito solicitado: "))
    plazo = int(input("Plazo del credito en meses: "))
    puntaje = int(input("Puntaje del historial crediticio del cliente (de 0 a 100): "))
    pagos_atrasados = int(input("Numero de pagos atrasados en el ultimo año: "))
    tiene_aval = input("El cliente tiene aval o garantia? (si/no): ").lower()

    # === FORMULAS INICIALES ===

    # 1 Calcular la cuota mensual aproximada del credito solicitado
    cuota_aproximada = (monto_solicitado / plazo) * 1.1

    # 2 Calcular relacion deuda/ingreso total
    deuda_total_mensual = deudas_actuales + cuota_aproximada
    proporcion_deuda = deuda_total_mensual / ingreso

    # === VALORES Y CONCEPTOS DE REFERENCIA ===
    # edad mínima aceptada: 21 años
    # edad máxima aceptada: 70 años
    # proporción máxima de deuda/ingreso aceptable: 0.4 (es decir, 40%)
    # puntaje mínimo de crédito aceptable: 50
    # número máximo de pagos atrasados permitidos: 3

    edad_minima = 21
    edad_maxima = 70
    proporcion_maxima = 0.4
    puntaje_minimo = 50
    max_pagos_atrasados = 3

    decision = ""
    riesgo = ""
    monto_aprobado = 0

    # === REGLA 1 FILTROS DE RECHAZO AUTOMATICO ===
    # La edad es menor que la edad mínima o mayor que la máxima.
    if edad < edad_minima or edad > edad_maxima:
        decision = "Credito rechazado"
        riesgo = "Alto"

    # El puntaje de crédito es menor al mínimo.
    elif puntaje < puntaje_minimo:
        decision = "Credito rechazado"
        riesgo = "Alto"

    # === REGLA 4 EXCEPCION POR AVAL ===

    # Si el cliente fue rechazado únicamente por puntaje de crédito un poco bajo (por
    # ejemplo, entre 45 y 49) 
    # Tiene aval o garantia (si)
    # Su proporción deuda/ingreso es menor o igual a 0.35, credito aprobado con monto reducido, Riesgo medio.
    if 45 <= puntaje <= 49 and tiene_aval == "si" and proporcion_deuda <= 0.35:
        monto_aprobado = monto_solicitado * 0.7
        decision = "Credito aprobado con monto reducido por contar con aval"
        riesgo = "Medio"

    # El número de pagos atrasados es mayor que el máximo permitido.
    elif pagos_atrasados > max_pagos_atrasados:
        decision = "Credito rechazado"
        riesgo = "Alto"
    # La proporción de deuda/ingreso es mayor a 0.6 (60%), incluso después de ajustar el monto
    elif proporcion_deuda > 0.6:
        decision = "Credito rechazado"
        riesgo = "Alto"

    else:
        # === REGLA 2 APROBACION CON MONTO COMPLETO ===

        # La proporción de deuda/ingreso es menor o igual a 0.35 (35%)
        # El puntaje de crédito es mayor o igual a 80
        # El número de pagos atrasados es 0 o 1
        if proporcion_deuda <= 0.35 and puntaje >= 80 and pagos_atrasados <= 1:
            monto_aprobado = monto_solicitado
            decision = "Credito aprobado por el monto completo"
            riesgo = "Bajo"

        # === REGLA 3 APROBACION CON MONTO REDUCIDO ===
        
        # El puntaje de crédito es mayor o igual a 60
        # La proporción de deuda/ingreso es mayor a 0.35 pero menor o igual a 0.5
        elif puntaje >= 60 and 0.35 < proporcion_deuda <= 0.5:

            # 1 Reducir el monto del crédito
            monto_aprobado = monto_solicitado * 0.7

            # 2 Volver a calcular la cuota y la proporción deuda/ingreso usando el nuevo mpnto
            cuota_nueva = (monto_aprobado / plazo) * 1.1
            deuda_nueva = deudas_actuales + cuota_nueva
            proporcion_nueva = deuda_nueva / ingreso

            # 3 Si con el nuevo monto la proporción de deuda/ingreso queda menor o igual a 0.4, entonces
            if proporcion_nueva <= proporcion_maxima:
                decision = "Credito aprobado con monto reducido"
                riesgo = "Medio"
            
            # Si aun con el monto reducido la proporción de deuda/ingreso sigue mayor a 0.4, entonces
            else:
                decision = "Credito rechazado"
                riesgo = "Alto"
                monto_aprobado = 0

        else:
            # Si no entra en ninguna de las reglas anteriores, se rechaza
            decision = "Credito rechazado"
            riesgo = "Alto"

    # === RESULTADOS DE SOLICITUD ===
    print()
    print("===== RESULTADOS DE SOLICITUD =====")
    print()
    print("Nombre: ", nombre)
    print("Edad: ", edad, "años") 
    print("Ingreso mensual: ", ingreso)
    print("Monto solicitado: ", monto_solicitado)
    print("Plazo: ", plazo, "meses")
    print("Proporcion deuda/ingreso: ", proporcion_deuda)
    print("Decision: ", decision)
    if monto_aprobado > 0:
        print("Monto aprobado: ", monto_aprobado)
    print("Nivel de riesgo: ", riesgo)
    print()

    # Ciclo para seguir evaluando solicitudes
    seguir = input("¿Deseas evaluar otra solicitud? (s/n): ").lower()




    