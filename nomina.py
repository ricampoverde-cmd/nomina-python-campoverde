# ==============================================================================
# SISTEMA DE NÓMINA MENSUAL - PROGRAMACIÓN I (ECOTEC)
# ==============================================================================

def validar_cedula(cedula):
    """Valida una cédula ecuatoriana mediante el algoritmo del dígito verificador."""
    # 1. Verificar longitud exacta de 10 dígitos y que todos sean números
    if len(cedula) != 10 or not cedula.isdigit():
        return False

    # 2. Verificar código de provincia (01 a 24, o 30 para el exterior)
    provincia = int(cedula[0:2])
    if not ((1 <= provincia <= 24) or provincia == 30):
        return False

    # 3. Verificar que el tercer dígito sea menor que 6
    tercer_digito = int(cedula[2])
    if tercer_digito >= 6:
        return False

    # 4. Multiplicar los 9 primeros dígitos por los coeficientes 2, 1, 2, 1...
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0

    for i in range(9):
        producto = int(cedula[i]) * coeficientes[i]
        # Si el resultado es mayor a 9, se resta 9
        if producto > 9:
            producto -= 9
        suma += producto

    # 5 y 6. Calcular el residuo de la suma para 10 y obtener dígito verificador
    residuo = suma % 10
    digito_verificador = 0 if residuo == 0 else 10 - residuo

    # 7. Comparar con el décimo dígito de la cédula
    ultimo_digito = int(cedula[9])
    return digito_verificador == ultimo_digito


def pedir_float(mensaje, permitir_cero=True):
    """Solicita un número decimal controlando errores de texto y valores negativos."""
    while True:
        try:
            valor = float(input(mensaje))
            if permitir_cero and valor < 0:
                print("Error: El valor no puede ser negativo. Intente nuevamente.")
            elif not permitir_cero and valor <= 0:
                print("Error: El valor debe ser mayor que 0. Intente nuevamente.")
            else:
                return valor
        except ValueError:
            print("Error: Debe ingresar un valor numérico válido (use punto para decimales).")

def pedir_texto(mensaje):
    """Solicita un texto no vacío y limpia espacios innecesarios."""
    while True:
        # Elimina espacios al inicio/final, junta espacios dobles y capitaliza
        texto = " ".join(input(mensaje).split()).title()
        
        if len(texto) == 0:
            print("Error: Este campo no puede quedar vacío. Intente nuevamente.")
        elif texto.isdigit():
            print("Error: Este campo no puede contener solo números. Intente nuevamente.")
        else:
            return texto

def pedir_horas_extra():
    """Solicita las horas extra como entero, validando que estén entre 0 y 60."""
    while True:
        try:
            horas = int(input("Horas extra trabajadas en el mes (0 - 60): "))
            if 0 <= horas <= 60:
                return horas
            else:
                print("Error: Las horas extra no pueden ser negativas ni superar 60 en el mes.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")


def main():
    print("=" * 55)
    print("       SISTEMA DE CÁLCULO DE ROL DE PAGOS")
    print("=" * 55)

    # 1. Ingreso de datos básicos
    nombre_empleado = pedir_texto("Nombre del empleado: ")
    # Mejora de validacion de cedula - Galo Jaramillo                             #numero_cedula = input("Número de cédula: ").strip()
    while True:
        numero_cedula = input("Número de cédula: ").strip()
        if validar_cedula(numero_cedula):
            break
        else:
            print("Cédula incorrecta, ingrese nuevamente.")
    # Validación obligatoria antes de continuar
    #if not validar_cedula(numero_cedula):
     #   print("\n[!] CÉDULA INVÁLIDA: El número ingresado no corresponde a una cédula ecuatoriana válida.")
      #  print("El programa finalizará sin realizar cálculos.")
       # input("\nPresione Enter para salir...")
        #return

    print("-> Cédula verificada correctamente.\n")
    cargo = pedir_texto("Cargo del empleado: ")

    # 2. Ingreso de datos numéricos con validación
    sueldo_base = pedir_float("Sueldo base mensual (USD): ", permitir_cero=False)
    horas_extra = pedir_horas_extra()
    bono_adicional = pedir_float("Bono adicional (USD, ingrese 0 si no aplica): ", permitir_cero=True)

    # 3. Cálculos de ingresos
    valor_hora = sueldo_base / 240
    pago_horas_extra = horas_extra * valor_hora * 1.5
    total_ingresos = sueldo_base + pago_horas_extra + bono_adicional

    # Validación de anticipos (no pueden superar el total de ingresos)
    while True:
        anticipos = pedir_float("Anticipos o préstamos a descontar (USD): ", permitir_cero=True)
        if anticipos > total_ingresos:
            print(f"Error: Los anticipos ($ {anticipos:.2f}) no pueden ser mayores al total de ingresos ($ {total_ingresos:.2f}).")
        else:
            break

    # 4. Cálculos de descuentos y sueldo neto
    aporte_iess = total_ingresos * 0.0945
    total_descuentos = aporte_iess + anticipos
    sueldo_neto = total_ingresos - total_descuentos
    
    #Calculo de decimo tercer sueldo mensualizado / Hugo Quinteros
    decimo_tercero = total_ingresos / 12

    # 5. Clasificación por rango salarial
    if sueldo_neto < 500:
        rango_salarial = "Rango bajo"
    elif sueldo_neto <= 1000:
        rango_salarial = "Rango medio"
    else:
        rango_salarial = "Rango alto"

    # 6. Salida de datos (Recibo ordenado)
    print("\n" + "=" * 55)
    print("                 RECIBO DE ROL DE PAGOS")
    print("=" * 55)
    print(f"Empleado      : {nombre_empleado}")
    print(f"Cédula        : {numero_cedula}")
    print(f"Cargo         : {cargo}")
    print("-" * 55)
    print("INGRESOS:")
    print(f"  Sueldo base            : $ {sueldo_base:>10.2f}")
    print(f"  Horas extra ({horas_extra} hrs)    : $ {pago_horas_extra:>10.2f}")
    print(f"  Bono adicional         : $ {bono_adicional:>10.2f}")
    print(f"  TOTAL INGRESOS         : $ {total_ingresos:>10.2f}")
    print("-" * 55)
    print("DESCUENTOS:")
    print(f"  Aporte personal IESS   : $ {aporte_iess:>10.2f}")
    print(f"  Anticipos / Préstamos  : $ {anticipos:>10.2f}")
    print(f"  TOTAL DESCUENTOS       : $ {total_descuentos:>10.2f}")
    print("=" * 55)
    print(f"SUELDO NETO A RECIBIR    : $ {sueldo_neto:>10.2f}")
    print(f"CLASIFICACIÓN            : {rango_salarial}")
    print("-" * 55)
    print("INFORMACIÓN ADICIONAL:")
    print(f"13ero mensualizado       : $ {decimo_tercero:>10.2f}")
    print("=" * 55)

    # Pausa final indispensable para que no se cierre rápido al abrir el .exe
    input("\nPresione Enter para cerrar el recibo...")


if __name__ == "__main__":
    main()
