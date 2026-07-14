prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
}

bodega = {
    'S001': [11990, 15],
    'S002': [24990, 8],
    'S003': [39990, 5],
    'S004': [18990, 10],
    'S005': [27990, 12],
    'S006': [19990, 20]
}

def leer_opcion():
    print("MENÚ PRINCIPAL")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    try:
        opcion = int(input("Ingrese una opción: "))
        return opcion
    except ValueError:
        print("Error: Debe ingresar un número entero.")
        return 0

def buscar_codigo(codigo, mi_bodega):
    if codigo in mi_bodega:
        return True
    return False

def unidades_categoria(categoria_buscar, mis_prendas, mi_bodega):
    total_unidades = 0
    if 'S001' in mis_prendas:
        datos = mis_prendas['S001']
        if datos[1] == categoria_buscar:
            total_unidades = total_unidades + mi_bodega['S001'][1]
            
    if 'S002' in mis_prendas:
        datos = mis_prendas['S002']
        if datos[1] == categoria_buscar:
            total_unidades = total_unidades + mi_bodega['S002'][1]
            
    if 'S003' in mis_prendas:
        datos = mis_prendas['S003']
        if datos[1] == categoria_buscar:
            total_unidades = total_unidades + mi_bodega['S003'][1]
            
    if 'S004' in mis_prendas:
        datos = mis_prendas['S004']
        if datos[1] == categoria_buscar:
            total_unidades = total_unidades + mi_bodega['S004'][1]
            
    if 'S005' in mis_prendas:
        datos = mis_prendas['S005']
        if datos[1] == categoria_buscar:
            total_unidades = total_unidades + mi_bodega['S005'][1]
            
    if 'S006' in mis_prendas:
        datos = mis_prendas['S006']
        if datos[1] == categoria_buscar:
            total_unidades = total_unidades + mi_bodega['S006'][1]
            
    print("Total de unidades disponibles:", total_unidades)

def busqueda_precio(p_min, p_max, mis_prendas, mi_bodega):
    print("Prendas encontradas en el rango:")
    hay_resultados = False
    
    if 'S001' in mi_bodega:
        datos_bodega = mi_bodega['S001']
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        if precio >= p_min and precio <= p_max and unidades > 0:
            datos_prenda = mis_prendas['S001']
            nombre = datos_prenda[0]
            print("-", nombre, "- S001")
            hay_resultados = True
            
    if 'S002' in mi_bodega:
        datos_bodega = mi_bodega['S002']
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        if precio >= p_min and precio <= p_max and unidades > 0:
            datos_prenda = mis_prendas['S002']
            nombre = datos_prenda[0]
            print("-", nombre, "- S002")
            hay_resultados = True
            
    if 'S003' in mi_bodega:
        datos_bodega = mi_bodega['S003']
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        if precio >= p_min and precio <= p_max and unidades > 0:
            datos_prenda = mis_prendas['S003']
            nombre = datos_prenda[0]
            print("-", nombre, "- S003")
            hay_resultados = True
            
    if 'S004' in mi_bodega:
        datos_bodega = mi_bodega['S004']
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        if precio >= p_min and precio <= p_max and unidades > 0:
            datos_prenda = mis_prendas['S004']
            nombre = datos_prenda[0]
            print("-", nombre, "- S004")
            hay_resultados = True
            
    if 'S005' in mi_bodega:
        datos_bodega = mi_bodega['S005']
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        if precio >= p_min and precio <= p_max and unidades > 0:
            datos_prenda = mis_prendas['S005']
            nombre = datos_prenda[0]
            print("-", nombre, "- S005")
            hay_resultados = True
            
    if 'S006' in mi_bodega:
        datos_bodega = mi_bodega['S006']
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        if precio >= p_min and precio <= p_max and unidades > 0:
            datos_prenda = mis_prendas['S006']
            nombre = datos_prenda[0]
            print("-", nombre, "- S006")
            hay_resultados = True
            
    if hay_resultados == False:
        print("No hay prendas en este rango de precios.")

def actualizar_precio(codigo, nuevo_precio, mi_bodega):
    if codigo in mi_bodega:
        datos_bodega = mi_bodega[codigo]
        datos_bodega[0] = nuevo_precio
        return True
    return False

def eliminar_prenda(codigo, mis_prendas, mi_bodega):
    if codigo in mi_bodega:
        del mis_prendas[codigo]
        del mi_bodega[codigo]
        return True
    return False

while True:
    opcion = leer_opcion()

    if opcion == 1:
        categoria_buscar = input("Ingrese categoría a consultar: ")
        unidades_categoria(categoria_buscar, prendas, bodega)

    elif opcion == 2:
        repetir_precios = True
        while repetir_precios == True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >= p_min:
                    repetir_precios = False
                else:
                    print("Error: El precio mínimo debe ser menor o igual al máximo.")
            except ValueError:
                print("Error: Debe ingresar números enteros.")
        
        busqueda_precio(p_min, p_max, prendas, bodega)

    elif opcion == 3:
        codigo_buscar = input("Ingrese código de la prenda: ")
        
        if buscar_codigo(codigo_buscar, bodega) == True:
            confirmar = input("¿Desea actualizar el precio? (s/n): ")
            if confirmar == 's':
                repetir_precio = True
                while repetir_precio == True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            actualizar_precio(codigo_buscar, nuevo_precio, bodega)
                            print("Precio actualizado")
                            repetir_precio = False
                        else:
                            print("El precio debe ser mayor que cero.")
                    except ValueError:
                        print("Error: Debe ingresar un número entero.")
            else:
                print("Operación cancelada.")
        else:
            print("El código no existe")

    elif opcion == 4:
        print("Registrar Nueva Prenda")
        
        pedir_codigo = True
        while pedir_codigo == True:
            codigo = input("Ingrese código: ")
            if codigo == "":
                print("Error: El código no puede estar vacío.")
            elif buscar_codigo(codigo, bodega) == True:
                print("Error: El código ya existe.")
            else:
                pedir_codigo = False
                
        pedir_nombre = True
        while pedir_nombre == True:
            nombre = input("Ingrese nombre: ")
            if nombre == "":
                print("Error: El nombre no puede estar vacío.")
            else:
                pedir_nombre = False
                
        pedir_categoria = True
        while pedir_categoria == True:
            categoria = input("Ingrese categoría: ")
            if categoria == "":
                print("Error: La categoría no puede estar vacía.")
            else:
                pedir_categoria = False
                
        pedir_talla = True
        while pedir_talla == True:
            talla = input("Ingrese talla: ")
            if talla == "":
                print("Error: La talla no puede estar vacía.")
            else:
                pedir_talla = False
                
        pedir_color = True
        while pedir_color == True:
            color = input("Ingrese color: ")
            if color == "":
                print("Error: El color no puede estar vacío.")
            else:
                pedir_color = False
                
        pedir_material = True
        while pedir_material == True:
            material = input("Ingrese material: ")
            if material == "":
                print("Error: El material no puede estar vacío.")
            else:
                pedir_material = False
                
        pedir_unisex = True
        while pedir_unisex == True:
            unisex_input = input("¿Es unisex? (s/n): ")
            if unisex_input == 's':
                es_unisex = True
                pedir_unisex = False
            elif unisex_input == 'n':
                es_unisex = False
                pedir_unisex = False
            else:
                print("Error: Debe ingresar únicamente 's' o 'n'.")
                
        pedir_numeros = True
        while pedir_numeros == True:
            try:
                precio = int(input("Ingrese precio: "))
                unidades = int(input("Ingrese unidades: "))
                if precio > 0 and unidades >= 0:
                    pedir_numeros = False
                else:
                    print("Error: El precio debe ser mayor a 0 y las unidades mayores o iguales a 0.")
            except ValueError:
                print("Error: El precio y las unidades deben ser números enteros.")
                
        prendas[codigo] = [nombre, categoria, talla, color, material, es_unisex]
        bodega[codigo] = [precio, unidades]
        print("Prenda agregada")

    elif opcion == 5:
        codigo_eliminar = input("Ingrese código de la prenda a eliminar: ")
        
        if eliminar_prenda(codigo_eliminar, prendas, bodega) == True:
            print("Prenda eliminada")
        else:
            print("El código no existe")

    elif opcion == 6:
        print("Programa finalizado")
        break