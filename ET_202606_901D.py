import os
os.system("cls")

paqute={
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
 print("HOLA")
def busqueda_precio(paquete, oferta, p_min, p_max):
   print("...")
def buscar_codigo():
   print("...")
def actualizar_precio():
    print("...")

def Agregar_paquete():
    codigo=str(input("Ingrese codigo del paquete: ")).strip() .lower()
    nombre=str(input("Ingrese Nombre del paquete: ")).strip() .lower()
    tipo=str(input("Ingrese el tipo (Aventura/relax/cultural): ")).lower()
    try:
        duracion=int(input("Ingrese duracion (dias): "))
    except ValueError:
       print("Error, ingrese un numero ")
    vuelo=str(input("¿Incluye vuelo? (s/n)"))
    guia=str(input("Incluye guia turistico (s/n): "))
    ciudad=str(int("Ingrese ciudad base: "))
    try:
     precio=int(input("Ingrese precio: "))
    except ValueError:
       print("ERROR, ingrese solo numeros") 
    cupos=int(input("Ingrese cupos: "))  


def Eliminar_paquete():
   print("...")



def leer_opcion():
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
        if opcion == "1":
          cupos_tipo()
        elif opcion == "2":
          #busqueda_precio()
        elif opcion == "3":
          actualizar_precio()
        elif opcion == "4":
          Agregar_paquete()
        elif opcion == "5":
         Eliminar_paquete()
      #  else:
         print("PROGRAMA FINALIZADO...")
        break
    except ValueError:
      print("INGRESE UNA OPCION VALIDA")



# For[colaccion de datos] in  items: 
# key , value