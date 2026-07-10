def validar_codigo(codigo, planes):
    if codigo.strip() == "":
        return False
    for clave in planes:
        if clave.upper() == codigo.upper():
            return False
    return True

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_tipo(tipo):
    return tipo.lower() in ['mensual', 'trimestral', 'anual']

def validar_duracion(duracion):
    return duracion > 0

def validar_piscina(piscina):
    return piscina.lower() in ['s', 'n']

def validar_clases(clases):
    return clases.lower() in ['s', 'n']

def validar_horario(horario):
    return horario.strip() != ""

def validar_precio(precio):
    return precio > 0

def validar_cupos(cupos):
    return cupos >= 0


def leer_opcion():
    try:
        opcion = int(input("ingrese opcion: "))
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("debe seleccionar una opcion valida")
            return None
    except ValueError:
        print("debe seleccionar una opción valida")
        return None


def cupos_tipo(tipo, planes, inscripciones):
    total_cupos = 0
    for codigo, datos in planes.items():
        if datos[1].lower() == tipo.lower():
            total_cupos += inscripciones[codigo][1]
    print(f"el total de cupos disponibles es: {total_cupos}")


def busqueda_precio(p_min, p_max, planes, inscripciones):
    resultados = []
    for codigo, datos_ins in inscripciones.items():
        precio = datos_ins[0]
        cupos = datos_ins[1]
        if p_min <= precio <= p_max and cupos > 0:
            nombre_plan = planes[codigo][0]
            resultados.append(f"{nombre_plan}--{codigo}")
            
    if len(resultados) > 0:
        resultados.sort()
        print(f"los planes encontrados son: {resultados}")
    else:
        print("no hay planes en esos precios.")


def buscar_codigo(codigo, diccionario):
    for clave in diccionario:
        if clave.upper() == codigo.upper():
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, inscripciones):
    if buscar_codigo(codigo, inscripciones):
        for clave in inscripciones:
            if clave.upper() == codigo.upper():
                inscripciones[clave][0] = nuevo_precio
                return True
    return False


def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
    if buscar_codigo(codigo, planes):
        return False
    
    cod_upper = codigo.upper()
    planes[cod_upper] = [nombre, tipo.lower(), duracion, acceso_piscina, incluye_clases, horario]
    inscripciones[cod_upper] = [precio, cupos]
    return True


def eliminar_plan(codigo, planes, inscripciones):
    if buscar_codigo(codigo, planes):
        clave_a_eliminar = None
        for clave in planes:
            if clave.upper() == codigo.upper():
                clave_a_eliminar = clave
                break
        
        if clave_a_eliminar:
            del planes[clave_a_eliminar]
            del inscripciones[clave_a_eliminar]
            return True
    return False


def main():
    planes = {
        'F001': ['plan Básico', 'mensual', 1, False, False, 'libre'],
        'F002': ['plan Full', 'mensual', 1, True, True, 'libre'],
        'F003': ['plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
        'F004': ['plan Senior', 'trimestral', 3, True, False, 'mañana'],
        'F005': ['plan Anual Pro', 'anual', 12, True, True, 'libre'],
        'F006': ['plan Nocturno', 'mensual', 1, False, True, 'noche']
    }

    inscripciones = {
        'F001': [14990, 30],
        'F002': [22990, 10],
        'F003': [39990, 0],
        'F004': [35990, 6],
        'F005': [159990, 2],
        'F006': [18990, 15]
    }

    while True:
        print("MENU PRINCIPAL")
        print("1. Cupos por tipo de plan")
        print("2. busqueda de planes por rango de precio")
        print("3. actualizar precio de plan")
        print("4. agregar plan")
        print("5. eliminar plan")
        print("6. salir")
        
        
        opcion = leer_opcion()
        
        if opcion is None:
            continue
            
        if opcion == 1:
            tipo = input("ingrese el tipo de plan que desea: ")
            cupos_tipo(tipo, planes, inscripciones)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("ingrese precio minimo: "))
                    p_max = int(input("ngrese precio maximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("el precio debe estar en numeros positivos")
                except ValueError:
                    print("debe ingresar valores enteros")
            
            busqueda_precio(p_min, p_max, planes, inscripciones)
            
        elif opcion == 3:
            while True:
                codigo = input("ingrese codigo del plan: ")
                try:
                    nuevo_precio = int(input("ingrese nuevo precio: "))
                    if nuevo_precio <= 0:
                        print("el precio debe ser un numero positivo")
                        continue
                except ValueError:
                    print("el precio debe ser un numero entero que sea valido.")
                    continue
                
                if actualizar_precio(codigo, nuevo_precio, inscripciones):
                    print("Precio actualizado")
                else:
                    print("el código no existe")
                
                resp = input("¿desea actualizar otro precio (s/n)?: ").lower()
                if resp == 'n':
                    break
                    
        elif opcion == 4:
            cod = input("ingrese codigo del plan: ")
            nom = input("ingrese nombre del plan: ")
            tip = input("ingrese tipo (mensual/trimestral/anual): ")
            
            try:
                dur = int(input("ingrese duración (meses): "))
                p_piscina = input("¿incluye acceso a piscina? (s/n): ")
                p_clases = input("¿incluye clases grupales? (s/n): ")
                hor = input("ingrese horario: ")
                pre = int(input("ingrese precio: "))
                cup = int(input("ingrese cupos: "))
            except ValueError:
                print("error: duracion-precio y cupos deben ser numeros enteroso")
                continue

            if not validar_codigo(cod, planes):
                print("error: codigo invalido")
            elif not validar_nombre(nom):
                print("error: el nombre no puede estar vacio")
            elif not validar_tipo(tip):
                print("error: tipo debe ser exactamente 'mensual', 'trimestral' o 'anual'")
            elif not validar_duracion(dur):
                print("error: la duracion debe ser mayor a 0")
            elif not validar_piscina(p_piscina):
                print("error: respuesta de piscina debe ser 's' o 'n'")
            elif not validar_clases(p_clases):
                print("error: respuesta de clases debe ser 's' o 'n'")
            elif not validar_horario(hor):
                print("error: el horario no puede estar vacío")
            elif not validar_precio(pre):
                print("error: el precio debe ser mayor a 0")
            elif not validar_cupos(cup):
                print("error: los cupos no pueden ser negativos")
            else:
                bool_piscina = True if p_piscina.lower() == 's' else False
                bool_clases = True if p_clases.lower() == 's' else False
                
                if agregar_plan(cod, nom, tip, dur, bool_piscina, bool_clases, hor, pre, cup, planes, inscripciones):
                    print("plan agregado")
                else:
                    print("el código ya existe")
                    
        elif opcion == 5:
            codigo = input("ingrese el código del plan a eliminar: ")
            if eliminar_plan(codigo, planes, inscripciones):
                print("plan eliminado")
            else:
                print("el código no existe")
                
        elif opcion == 6:
        
            break

main()