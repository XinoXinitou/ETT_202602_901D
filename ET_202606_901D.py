import os
os.system("cls")

paquete={
    'TW001': ['Caribe Express', 'Relax', 7 , True, False, 'Santiago'],
    'TW002': ['Aventura Patagonia', 'Aventura', 10, False, True,'Puerto Montt'],
    'TW003': ['Europa Cultural', 'cultural',15,True,False, 'Santiago'],
    'TW004': ['Altiplano Trek','Aventura', 8, False, True,'Arica'],
    'TW005': ['Playa Relax','Relax', 5,True,False,'La serena'],
    'TW006': ['Santiago Historico', 'Cultural', 3, False,True,'Santiago']
}

oferta= {
    'TW001' : [850000, 20],
    'TW002' : [620000, 12],
    'TW003': [2990000, 0],
    'TW004': [480000,8],
    'TW005': [390000, 15],
    'TW006': [180000, 250],

}

def cupos_tipo():
 print('''CUPOS POR TIPO DE PAQUETE
--------------------------------------''')
 
def busqueda_precio():
  print('''BUSQUEDA POR PRECIOS
-----------------------------------------------''')
  try:
            p_minimo = int(input("Ingrese el precio minimo: "))
            p_max = int(input("Ingrese precio maximo: "))
  except ValueError:
            print("Debe ingresar numeros enteros.")
  except ValueError:
       print("Debe ingresar numeos enteros")


def buscar_codigo():
   print('''BUSCAR POR CODIGO
-----------------------------------------------''')
   


def actualizar_precio():
    print('''ACTUALIZAR PRECIO
-----------------------------------------------''')

def Agregar_paquete():
    print('''AGREGAR PAQUETE
-------------------------------------------------''')
    codigo=str(input("Ingrese codigo del paquete: ")).strip() .lower()
    nombre=str(input("Ingrese Nombre del paquete: ")).strip() .lower()
    tipo=str(input("Ingrese el tipo (Aventura/relax/cultural): ")).lower()
    try:
        duracion=int(input("Ingrese duracion (dias): "))
    except ValueError:
       print("Error, ingrese un numero ")
    vuelo=str(input("¿Incluye vuelo? (s/n)"))
    if vuelo == "s":
        True
    else:
       False

    guia=str(input("Incluye guia turistico (s/n): "))
    if guia == "s":
        True
    else:
       False
    ciudad=str(int("Ingrese ciudad base: "))
    try:
     precio=int(input("Ingrese precio: "))
    except ValueError:
       print("ERROR, ingrese solo numeros") 
    cupos=int(input("Ingrese cupos: "))  
    paquete[Agregar_paquete].append(codigo, nombre, tipo,duracion,vuelo,guia,ciudad,precio,cupos)
    print("Paquete agregado")


def Eliminar_paquete():
    print('''ELIMINAR PAQUETE
------------------------------------------''')
    nombre = input("Ingrese nombre del paquete a eliminar: ")
    for nombre in paquete.values():
        if nombre in paquete:
            paquete.remove(nombre)
            break


while True:
    try:
        print('''
    ========== MENÚ PRINCIPAL==========
    1. Cupos por tipo de paquete
    2. Búsqueda de paquetes por rango de precio
    3. Actualizar precio del paquete
    4. Agregar paquete
    5. Eliminar paquete
    6. Salir
    ======================================
    ''')
        opcion= int(input("Ingrese opcion: "))
        if opcion == 1:
          cupos_tipo()
        elif opcion == 2:
          busqueda_precio()
        elif opcion == 3:
          actualizar_precio()
        elif opcion == 4:
          Agregar_paquete()
        elif opcion == 5:
         Eliminar_paquete()
        elif opcion == 6:
         print("PROGRAMA FINALIZADO...")
         break
    except ValueError:
      print("INGRESE UNA OPCION VALIDA")

