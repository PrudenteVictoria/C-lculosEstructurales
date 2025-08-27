#IMPORTS
import numpy as np
import matplotlib.pyplot as plt
import math
import sys
from prettytable import PrettyTable
tabla = PrettyTable()
#DEFINO LAS FUNCIONES AL INICIO DEL PROGRAMA
#Inicio de sesión
def login ():
        intentos_max=5
        count=0 #contador de intentos
        while count < intentos_max:
                count+=1 #se suma un intento al contador de intentos por vuelta al bucle
                user=input("Ingrese su usuario: ")
                password=input("Ingrese su clave: ")
                if user == "alumno" and password == "cudi123": #El usuario asignado será "alumno" y la contraseña "cudi123"
                        print("El inicio de sesión al sistema fue exitoso.")
                        return True #la función devuelve el boolean True
#Si algún dato ingresado es incorrecto, saldrá mensaje de error y el usuario tendrá la posibilidad de volver a intentarlo 5 veces. De lo contrario, su usuario se bloqueará y termina el programa.
                else:
                        print("El nombre de usuario o clave ingresados son incorrectos. Inténtelo nuevamente.")
                        print("Le quedan", intentos_max-count, "intentos.")
#Si los intentos son igual a la cantidad de veces que la condición para entrar al while, significa que se llegó a la cantidad de veces deseada para bloquear el programa.
                if count == intentos_max:
                        print("Lo ha intentado muchas veces, su usuario fue bloqueado. ")
                        return False #corta el programa y no es posible ingresar a la herramienta.

#Añadir coordenadas en sus respectivos arrays
def add_coordenadas (x, y, num_habitacion, habitaciones_x_piso, habitaciones_y_piso):
        if (x < 0 or y < 0) or (x > 1000 or y > 1000):
                print("La coordenada ingresada está fuera del terreno, vuelva a intentarlo")
        else:
                habitaciones_x_piso[num_habitacion].append(x)#Si las coordenadas son correctas, se añaden a las arrays
                habitaciones_y_piso[num_habitacion].append(y)
                return True

#Función para el gráfico cartesiano
def create_plano(habitaciones_x, habitaciones_y, title):
        plt.figure(figsize=(8, 6))#se crea la figura para el gráfico con el parámetro de figsize que define el tamaño en pulgadas.
        for i in range(len(habitaciones_x)): #se itera sobre la cantidad de habitaciones (longitud del array)
                if len(habitaciones_x[i]) > 0:
# Calcular el centro de la habitación para colocar el nombre en esa posición
                        x_center = sum(habitaciones_x[i]) / len(habitaciones_x[i])
                        y_center = sum(habitaciones_y[i]) / len(habitaciones_y[i])
                        habitacion_label = f'Habitación {i + 1}' #se almacena el nombre de la habitación
                        plt.text(x_center, y_center, habitacion_label, fontsize=10, ha='center', va='center')  #la función de plt es añadir texto al gráfico. Se usa ha='center' y va='center' para centrar el nombre
                plt.plot(habitaciones_x[i], habitaciones_y[i], 'b-', label=f'Habitación {i + 1}') #con plt.plot se trazan los puntos con 'b-' que es la línea azul con la que se dibuja.
        plt.xlabel('Coordenada X')#nombres a los ejes
        plt.ylabel('Coordenada Y')
        plt.title(title)#título para el programa
        plt.grid(True)#aparece la cuadrícula
        plt.show()#muestra el gráfico

#Función para el área de un polígono: con puntos cartesianos como vértices se formaron polígonos para simular las habitaciones (área de piso).
def shoelace_funcion (habitaciones_x, habitaciones_y):
        n=len(habitaciones_x)#recorrer el largo del array de habitaciones, el parámetro que se usará despues es con la posición 1 porque más adelante itera sobre las habitaciones así recorre específicamente cada habitación para tomar sus coordenadas.
        determinante=0#se define la variable del determinante.
        for i in range (n):#calcula el área por piso de habitación y se adhiere al array areas=[], se repite por piso y luego se sumarán todas para calcular el área total.
                #Se usa el parámetro n para que itere la cantidad de veces que se ingresó x.
                determinante+=(habitaciones_x[i]*habitaciones_y[(i+1)%n])-(habitaciones_x[(i+1)%n]*habitaciones_y[i])#La operación (i+1) % n asegura que, cuando i es igual a n-1, el siguiente índice sea 0, cerrando así el polígono. Esto es útil para iterar a través de los vértices en un bucle y garantizar que el último vértice se conecte al primer vértice.
        return abs(determinante)/2#se termina la fórmula dividiendo el determinante por 2

#cálculo de áreas de paredes 1 y 2 pisos respectivamente (se diferencia con el nombre de la lista, una es paredes1 y la otra paredes2)
def area (h,L):
        area=h*L
        return area

#Si hay un array de un piso, que dentro contiene arrays de habitaciones, entonces la función recorre el array y recorre el array anidado uno por uno y suma sus elementos para calcular un total.
def recorrido_array_anidado_areas (array):
        suma=0
        for habitacion in array:#1 o 2 (piso1 o piso2)
        # Bucle interno para recorrer los elementos de cada subarray y sumarlos
                for dato in habitacion:
                        suma+= dato
        return suma

def volumen (area, espesor):#volumen
        volumen=area*espesor
        return volumen

def calcular_distancia(x1, y1, x2, y2):
        distancia=math.sqrt((x2 - x1)**2+(y2 - y1)**2)
        return distancia

def volumen2(ancho, largo, alto):
        vol=ancho*largo*alto
        return vol

def conversor_cm_a_metro(cm):
        m=cm/100
        return m

def conversor_n_a_kgf (newtons):#n/m2 a kgf/m2
        # 1MPa=1000000 N/m²
        kgf=newtons/9.80665
        return kgf

#materiales y proporciones:
#hormigón: Cemento: Arena: Piedra = 1:2:3 (proporción por volumen)
#losas: cemento:arena 1:3
#mortero sin cal: 1:4 (cemento:arena) por volumen
#mortero con cal: 1:1:6 (cemento:cal:arena) por volumen
#ladrillos: COLUMNAS 0.comun macizo | 1.cerámico no portante | 2.cerámico portante | 3.cemento | 4.bovedilla pol. | 5. bovedilla ladr.
ladrillos=np.array([#se usa np para acceder más rápido a las matrices.
        [1.7, 4.7, 5.6, 13.3, 0.92, 9.00],  # peso x unidad kg       FILA 0
        [102.4, 16, 15, 12.5, 12, 7],  # unidades por m2             FILA 1
        [56, 142, 248, 500, 302, 276],  # precio x unidad          FILA 2    
        [0.25,0.33,0.33,0.39,0,0],#largo
        [0.12,0.18,0.18,0.19,0,0]#alto
])#0.piedra | 1.cal | 2.cemento | 3.arena
materiales=np.array([
        [1700, 30, 50, 1500],  # Peso kg/m3 o x bolsa
        [10566.41, 1889, 2962, 4276.90]  # 
])#0.vigueta pretensada(techo) | 1.Tirante de madera de pino 2 x 6 (opción barata) | 2.Viga de Acero I | 3. fierro hierro
vigas=np.array([
        [58, 8, 37.68, 2.6],  # Peso kg
        [4, 4.27, 6, 12],#metros
        [5739, 2139, 9300, 1480]  # Precios por mts 6739, 4139, 34300, 1780
])

def viento(zona,areaTotalPiso,altoTotal):
        #carga de viento: qz = 0,613 x V**2 x kzt x kd x I x kz (norma de viento 2005)
        #qz (presión dinámica), v (velocidad básica metro por segundo(45.0 en buenos aires según norma de viento)),kz(coeficiente para la presión dinámica), kd (Factor de direccionalidad (valor de edificios)), I (factor de importancia (categoría II(otros edificios que no sean instalaciones de otras categorías))), Kzt(factor topográfico(1=llano))
        if zona == "1": #categoría de exposición D (cerca de la costa)
                cd=0.8#coeficiente de arrastre (más resistencia del objeto por vientos más fuertes) VALOR APROXIMADO
                presionDinamica_qz=0.613*45.0**2*1.18*0.85*1.00*1
                fuerzaViento=presionDinamica_qz*areaTotalPiso*cd
                return fuerzaViento
        else:#categoría de exposición A (ciudad)
                cd=0.6#coeficiente de arrastre VALOR APROXIMADO
                kz=2.01*(altoTotal/457)**(2/5)#2.01 coeficiente de exposición
                presionDinamica_qz=0.613*45.0**2*kz*0.85*1.00*1
                fuerzaViento=presionDinamica_qz*areaTotalPiso1*cd#N/m2
                return fuerzaViento

def cantConcreto(fuerzaViento, areaTotalPiso):
        cantConcreto=(fuerzaViento/3187.1612)*areaTotalPiso#m3 (resistencia hormigón)
        return cantConcreto

def peso_concretoMezcla(cantidadConcreto):
        #mezcla de concreto
        #si yo necesito 300kg de cemento por m3 de concreto, cuántas bolsas de 30 kg necesito? también, teniendo en
        #cuenta que por cada volumen de cemento son 2 de arena y 3 de piedra, cuántos m3 necesito de cada uno
        volCemento=(300/1400)*cantidadConcreto#1400 densidad del cemento
        bolsas_cemento=(volCemento*1400)/30#se multiplica de nuevo por la densidad para pasarlo a kg y dividirlo por 30kg por bolsa
        cantArena_m3=volCemento*2
        cantPiedra_m3=volCemento*3

        concreto_pesoCemento=bolsas_cemento*materiales[0,2]
        concreto_pesoArena=cantArena_m3*materiales[0,3]
        concreto_pesoPiedra=cantPiedra_m3*materiales[0,0]

        pesoTotalConcreto=concreto_pesoCemento+concreto_pesoArena+concreto_pesoPiedra
        return pesoTotalConcreto

def precio_concretoMezcla(cantidadConcreto):
        volCemento=(300/1400)*cantidadConcreto#1400 densidad del cemento​
        bolsas_cemento=(volCemento*1400)/30
        cantArena_m3=volCemento*2
        cantPiedra_m3=volCemento*3

        concreto_precioCemento=bolsas_cemento*materiales[1,2]
        concreto_precioArena=cantArena_m3*materiales[1,3]
        concreto_precioPiedra=cantPiedra_m3*materiales[1,0]

        precioConcreto=concreto_precioCemento+concreto_precioArena+concreto_precioPiedra
        return precioConcreto

def calc_ladrillos(areaTotalPiso):
        #cant de ladrillos por m2 / PRECIO y PESO
        cantLadrilloTecho=ladrillos[1,5]*areaTotalPiso #en este caso, se accede a la matriz con el número de fila (1) columna (5).
        return cantLadrilloTecho


def perimetro(lados_piso):
        sumaPer=0
        for habitacion in lados_piso:
                perimetro=sum(habitacion)*2
                sumaPer+=perimetro
        return sumaPer

def calc_fierros_y_peso(perimetro):
        largo_fierro=vigas[1,3] #perimetro * 4 porque son 4 fierros por lado
        cantidad_fierros=(perimetro*4)/largo_fierro #Cantidad total de fierros necesarios
        peso_total=cantidad_fierros*vigas[0,3]*largo_fierro #peso total en kg

        return cantidad_fierros, peso_total

def seccion_columna(resistencia_requerida,resistencia_material):
        area=resistencia_requerida/resistencia_material
        return area

def ladrillosPared(largo_ladrillos,alto_ladrillos):
        l=largo_ladrillos
        ejmh=0.015#aprox
        a=alto_ladrillos
        ejmv=ejmh
        cl=1/((l+ejmh)*(a+ejmv))#devuelve u/ de ladrillos x m2
        # CL: Cantidad de ladrillos por metro cuadrado
        # L: Largo del ladrillo
        # EJMH: Espesor horizontal de la junta de mortero
        # A: Alto del ladrillo
        # EJMV: Espesor vertical de la junta de mortero
        return cl

#mortero con cal: 1:1:6 (cemento:cal:arena) por volumen
def mortero(m3_mortero):
        volCemento=(300/1400)*m3_mortero#1400 densidad del cemento
        bolsas_cemento=(volCemento*1400)/30#se multiplica de nuevo por la densidad para pasarlo a kg y dividirlo por 30kg por bolsa
        cantArena_m3=volCemento*6
        cantCal_m3=volCemento

        mortero_pesoCemento=bolsas_cemento*materiales[0,2]
        mortero_pesoArena=cantArena_m3*materiales[0,3]
        mortero_pesoCal=cantCal_m3*materiales[0,1]

        mortero_precioCemento=bolsas_cemento*materiales[1,2]
        mortero_precioArena=cantArena_m3*materiales[1,3]
        mortero_precioCal=cantCal_m3*materiales[1,1]

        pesoTotalMortero=mortero_pesoCemento+mortero_pesoArena+mortero_pesoCal
        precioTotalMortero=mortero_precioCemento+mortero_precioArena+mortero_precioCal
        return pesoTotalMortero, precioTotalMortero

# Calcular el número mínimo de vigas necesarias
def calcular_cantidad_vigas(carga_total,resistencia_viga):
        numvigas=carga_total/resistencia_viga
        return numvigas

#inercia
def calc_inercia(b,h):
        i=(b*(h**3))/12
        return i

#momento máximo
def momento_maximo(resistenciaNominal,momentoInercia):
        momento_máximo=(resistenciaNominal*momentoInercia)/1.5#(factor de seguridad)
        return momento_máximo

#PROGRAMA PRINCIPAL
#Bienvenida y título
title="BIENVENIDOS AL PROGRAMA DE CONSTRUCCION DE VIVIENDA DE LA CIUDAD DE BUENOS AIRES"
marco="-"*len(title)
print(marco)
print(title)
print(marco)

#A continuación, se ingresará la información necesaria a partir de un plano arquitectónico dado. Si los datos ingresados son incorrectos ya sea por incompatibilidades o datos ilógicos se ingresará nuevamente luego de un mensaje de error.
verificacion=True
if login(): #Sólo ingresará a la herramienta si la función devuelve True, valor designado en el ingreso correcto del usuario y contraseña.
        print("Por favor, responda el siguiente cuestionario.")

#Antes de iniciar la herramienta, se verifica si el usuario realmente quiere hacer una casa. En caso de respuesta negativa, se negará el uso del programa.
        #valor que da inicio al while para comenzar con la verificación.
        while verificacion:
                confirmacion=input("¿Es su obra la construcción de una casa habitación o vivienda?")
                if confirmacion.lower() == "no": #Se usa el .lower() para asegurar de una manera más simplificada que cualquier mayúscula ingresada se convierta en minúscula y se eviten problemas.
                        print("Lo sentimos, este programa no satisfará sus necesidades. Intente con otro programa.")
                        verificacion=False #El programa termina.
                elif confirmacion.lower() == "si":
                        verificacion=10
                        break
                else:
                        print('Respuesta inválida. Por favor, ingrese "si" o "no"')

if verificacion == 10:#el programa se ejecuta si 'verificacion' vale 1, esto evita que se ejecute el programa si el usuario no quiera hacer una casa.
#Almacenamos datos importantes del plano arquitectónico en cuestión y se genera un plano referencial para ayudarnos durante el cálculo.
#Una vez que se haya ingresado correctamente la contraseña y la finalidad del usuario al momento de utilizar la herramienta sea para la construcción de una casa hogar o vivienda, comienza a ejecutarse la herramienta de construcción.
        while True:
                zona=input("¿Cuál será la zona de su construcción? Elija una opción. \n1.Cerca de la costera. \n2.Lejos de la costera.")
                if zona == 1:
                        lugar="Costera"
                else:
                        lugar="lejos de la costera"
                if zona not in ("1","2"):
                        print("Ingrese una opción válida.")
                else:
                        break
        print("¿Cuántos pisos tendrá su vivienda?")
        while True:
                print("1. Un piso \n2. Dos pisos")#dos opciones porque es un programa básico...
                try:#En los menús utilizo la función try para evitar errores y si los hay los manda al except
                        pisos=int(input())
                        if pisos not in (1,2): #no está en la colección 1 o 2
                                print("El programa está desarrollado para la construcción de viviendas de uno o dos pisos.")
                        elif pisos == 1:
                                habitaciones_x_1=[[],[],[],[]] #Se definen 2 arrays que anidan dentro 4 arrays que representan a 4 habitaciones como máximo.
                                habitaciones_y_1=[[],[],[],[]]
                                break
                        else:# Pisos == 2
                                habitaciones_x_1=[[],[],[],[]] #Se definen 4 arrays que anidan dentro 4 arrays que representan los 2 pisos y a 4 habitaciones como máximo por piso.
                                habitaciones_y_1=[[],[],[],[]]

                                habitaciones_x_2=[[],[],[],[]]
                                habitaciones_y_2=[[],[],[],[]]
                                break
                except ValueError:
                        print("Ingrese una opción válida. Debe ser un número entero (1 o 2).")

#dimensiones de la casa en general, de frente
        print("Ingrese las dimensiones de su vivienda.")
        while True:
                if pisos == 1:#alto
                        altoTotal=float(input("Ingrese el alto de la vivienda:"))#si pisos == 1, entonces se usa el valor de altoTotal
                if pisos == 2:#si pisos == 2, entonces se evalúa la altura de ambos pisos que la suma de los mismos debe ser igual a la altura total.
                        alto_piso1=float(input("Ingrese el alto del primer piso:"))
                        alto_piso2=float(input("Ingrese el alto del segundo piso:"))
                        altoTotal= alto_piso1+alto_piso2
                if (altoTotal or alto_piso1 or alto_piso2) < 2.60: #la altura debe ser mayor a 2,60m en locales de primera clase (baños, cocina, lavadero no, son de segunda clase (2.10m)) según el código de edificación de la ciudad Buenos Aires.
                        print("La altura debe ser mayor a 2.60 mts. Por favor, ingrese valores válido.")
                elif altoTotal > 9: #la altura no debe superar los 9m según el código de edificación de la ciudad de Buenos Aires, no debe superar tampoco los 3m
                        print("La altura de un piso no debe superar los 9 m. Vuelva a ingresar los datos")
                else:
                        break


# *** se evalúa si la primer coordenada es igual a la última usando un contador = -1 (así el primer intento es 0) de intentos de coordenadas,
#el número que queda almacenado en el contador será la posición del array donde se ubica la última coordenada ingresada, así se podrá comparar
#si la última coordenada es igual a la primera así el polígono se cierra y se puede calcular el área.
        areas=[[],[]]
        #Bucles anidados para que se ingresen los datos según la cantidad de pisos y la cantidad de habitaciones.
        for i in range(pisos):#Bucle para repetir la cantidad de pisos, primera vuelta piso 1, segunda vuelta piso dos.
                title1="Plano de la Casa - Primer piso"#títulos para el programa de gráficos
                title2="Plano de la Casa - Segundo piso"
                while True:
                        habitaciones=int(input(f"Ingrese la cantidad de habitaciones que tendrá en el piso {i+1}: "))
                        if habitaciones < 1 or habitaciones > 4:
                                print("Ingrese un valor válido. El programa construye hasta 4 habitaciones.")
                        else:
                                break
                #creamos dos arrays para calcular el área de las paredes. Cuando piso == 0 (piso1), o sea en la primer avuelta del for que recorre los pisos, se crea un array, cuando llega al segundo piso, se crea otro.
                if i == 0:
                        areasParedes1=[[] for _ in range(habitaciones)]#se crea un array con la extensión == a la cantidad de habitaciones. "_" porque no es una variable que necesite definirse con un nombre porque no la voy a usar.
                        lados_piso1=[[] for _ in range(habitaciones)]
                if i == 1:
                        areasParedes1=[[] for _ in range(habitaciones)]
                        areasParedes2=[[] for _ in range(habitaciones)]
                        lados_piso2=[[] for _ in range(habitaciones)]
                        lados_piso1=[[] for _ in range(habitaciones)]
                areasPuertas1=[[] for _ in range(habitaciones)]
                for j in range(habitaciones):#for anidado para repetir el ingreso de datos según la cantidad de habitaciones a partir de la cantidad de pisos. Primera vuelta, se ingresan las habitaciones del primer piso, segunda, las del segundo.
                        print("Sus habitaciones serán", habitaciones,". Ingrese correctamente las coordenadas necesarias para la habitación número",j+1,"del piso", i+1, "(recuerde la numeración de las habitaciones): ")
                        print("Tenga en cuenta que las coordenadas deben ser ingresadas en orden, es decir, debe haber una unión entre una coordenada y la otra. ")
                        if i == 0: #para que ejecute este bloque en la primera vuelta del for (para piso 1)
#coordenadas de los vértices de la habitación
                                while True: #Otro bucle con la condición True para que se ingrese la cantidad necesaria de coordenadas.
                                        try:
                                                option=int(input("1. Agregar nueva coordenada.\n0. Salir"))#menú de opciones.
                                                if option == 1:
                                                        posicion1=-1
                                                        x=float(input("Ingrese el valor de x para un punto determinado: "))#Las coordenadas deben ser en metros.
                                                        y=float(input("Ingrese el valor de y para un punto determinado: "))
                                                        if add_coordenadas(x,y,j,habitaciones_x_1,habitaciones_y_1):#Se llama a la función y se le asignan parámetros para reemplazar
                                                                posicion1+=1# *** LEER REFERENCIAS A PRINCIPIO DE BLOQUe
                                                elif option == 0: #antes de cerrar el bloque y aprobar el ingreso de las coordenadas, se evalúa si posición 0 es == a última posición
                                                        if (habitaciones_x_1[j][0] == habitaciones_x_1[j][posicion1-1]) and (habitaciones_y_1[j][0] == habitaciones_y_1[j][posicion1-1]): #Si se da la igualdad se sigue con la herramienta.
                                                                break
                                                        else: #sino, se elimina el último elemento del array(las coordenadas de la habitación ingresada en la habitación (j) en cuestión) y se reinicia la secuencia así se ingresan datos correctos nuevos.
                                                                print("Para terminar la habitación, el primer vértice de la habitación ingresado debe ser igual al último para cerrar el polígono y poder sacar su área. Vuelva a ingresar los vértices nuevamente.")
                                                                habitaciones_x_1[j]=[]
                                                                habitaciones_y_1[j]=[]
                                                                posicion1=-1
                                                elif option not in (1,0):#redundante porque tuve un error medio raro, sino else.
                                                        print("Ingrese una opción válida.")
                                        except ValueError:
                                                print("Ingrese una opción válida. Debe ser un número entero (1 o 2).")
                                print(f"Ingreso de datos para habitación número {j+1} exitoso. ")
#calcular lados con coordenadas: Distancia = √((x2 - x1)^2 + (y2 - y1)^2)
                                lado1=calcular_distancia(habitaciones_x_1[j][0], habitaciones_y_1[j][0], habitaciones_x_1[j][1], habitaciones_y_1[j][1])
                                lado2=calcular_distancia(habitaciones_x_1[j][1], habitaciones_y_1[j][1], habitaciones_x_1[j][2], habitaciones_y_1[j][2])
                                lados_piso1[j].append(lado1)
                                lados_piso1[j].append(lado2)
#ÁREA de cada pared
                                while True:
                                        altoPared=float(input("Ingrese el alto de la pared de la habitación: "))
                                        if altoPared > altoTotal:
                                                print("Ingrese un valor válido. Su pared no puede superar el alto de la casa.")
                                        else:
                                                break
                                for k in range(len(habitaciones_x_1[j])-1):
                                        print(f"Ingrese las dimensiones de la pared {k+1} de la habitación {i+1}.")
                                        while True:
                                                largoPared=float(input("Ingrese el largo de las paredes de la habitación: "))
                                                if largoPared < 1.50 or largoPared > 100: #largo mínima a partir de un baño.
                                                        print("Ingrese medidas válidas según el código de edificación de la ciudad de Buenos Aires.")
                                                else:
                                                        areaPared=area(altoPared, largoPared)
                                                break
                                areasParedes1[j].append(areaPared)
#ingresar puertas y ventanas
                                while True:
                                        puertas=int(input(f"Cuántas puertas tiene la habitación {j+1}?"))
                                        if puertas > 10 or puertas < 0:
                                                print("Ingrese un valor válido. Tenga en cuenta que su habitación no pude tener más de 10 puertas.")
                                        elif puertas == 0:
                                                break
                                        else:
                                                altoPuerta=float(input("Ingrese el alto de su puerta"))
                                                if altoPuerta < 0.99:
                                                        print("Su puerta no debe ser menor de 2m")
                                                else:
                                                        anchoPuerta=float(input("Ingrese el ancho de las puertas: "))
                                                        if anchoPuerta < 0.62 or anchoPuerta > 1.30:
                                                                print("La puerta no debe medir menos de 0.62cm de ancho ni más de 1.30mts. ")
                                                        else:
                                                                areaPuertas=area(altoPuerta, anchoPuerta)*puertas
                                                                areasPuertas1[j].append(areaPuertas)
                                                                print("Ahora, los datos de las ventanas.")
                                                                break
                                while True:
                                        ventanas=int(input("¿Cuántas ventanas tiene la habitación?"))
                                        if ventanas == 0:
                                                break
                                        if ventanas < 0 or ventanas > 6:#valor inventado, como para hacer 4 ventanas por pared externa.
                                                print("Ingrese valores válidos")
                                        else: #pido un solo tamaño tanto de puertas como de ventanas porque es lo ideal, lo simétrico. Son casas básicas, no exóticas.
                                                altoVentanas=float(input("Ingrese el alto de las ventanas."))
                                                if altoVentanas <= 0 or altoVentanas > altoPared:
                                                        print("Ingrese valores válidos. Tenga en cuenta que la ventana no puede superar el alto de la pared.")
                                                else:
                                                        anchoVentanas=float(input("Ingrese el ancho de la ventana: "))
                                                        if anchoVentanas < 0.35 or anchoVentanas > largoPared:
                                                                print("Ingrese valores válidos. Tenga en cuenta que la ventana no puede superar el largo de la pared.")
                                                        else:
                                                                areasVentanas1=[[] for _ in range(habitaciones)]
                                                                areaVentanas=area(altoVentanas, anchoVentanas)*ventanas
                                                        areasVentanas1[j].append(areaVentanas)
                                                        break
#se calcula el área del piso (=techo).
                                areaHabitacion=(shoelace_funcion(habitaciones_x_1[j],habitaciones_y_1[j]))
                                areas[i].append(areaHabitacion)
#se repite el código para el segundo piso
                        if i == 1: #para que ejecute este bloque en la segunda vuelta del for (para piso 2)
                                areaParedes=0
                                while True: #Otro bucle con la condición True para que se ingrese la cantidad necesaria de coordenadas.
                                        try:
                                                option=int(input("1. Agregar nueva coordenada.\n0. Salir")) #menú de opciones.
                                                if option == 1:
                                                        posicion2=-1
                                                        x=float(input("Ingrese el valor de x para un punto determinado: "))
                                                        y=float(input("Ingrese el valor de y para un punto determinado: "))
                                                        if add_coordenadas(x,y,j,habitaciones_x_2,habitaciones_y_2):#Se llama a la función y se le asignan parámetros para reemplazar
                                                                posicion2+=1# *** LEER REFERENCIAS A PRINCIPIO DE BLOQUE
                                                if option == 0: #se hace la misma secuencia que con el piso anterior
                                                        if (habitaciones_x_2[j][0] == habitaciones_x_2[j][posicion2-1]) and (habitaciones_y_2[j][0] == habitaciones_y_2[j][posicion2-1]):
                                                                break
                                                        else: #sino, se reinicia la secuencia así se ingresan datos correctos nuevos.
                                                                print("Para terminar la habitación, el primer vértice de la habitación ingresado debe ser igual al último para cerrar el polígono y poder sacar su área. Vuelva a ingresar los vértices nuevamente.")
                                                                habitaciones_x_1[j]=[]
                                                                habitaciones_y_1[j]=[]
                                                                posicion2=-1
                                                elif option not in (1,0):
                                                        print("Ingrese una opción válida.")
                                        except ValueError:
                                                print("Ingrese una opción válida. Debe ser un número entero (1 o 2).")

#calcular lados con coordenadas: Distancia = √((x2 - x1)^2 + (y2 - y1)^2)
                                lado1=calcular_distancia(habitaciones_x_2[j][0],habitaciones_y_2[j][0],habitaciones_x_2[j][1],habitaciones_y_2[j][1])
                                lado2=calcular_distancia(habitaciones_x_2[j][1],habitaciones_y_2[j][1],habitaciones_x_2[j][2],habitaciones_y_2[j][2])
                                lados_piso2[j].append(lado1)
                                lados_piso2[j].append(lado2)
#se calcula el área.
                                areaHabitacion=(shoelace_funcion(habitaciones_x_2[j],habitaciones_y_2[j]))
                                areas[i].append(areaHabitacion)

                                #otros while para ingresar las dimensiones de las paredes
                                print(f"Ingreso de datos para habitación número {j+1} exitoso. ")
#area de cada pared
                                while True:
                                        altoPared=float(input("Ingrese el alto de la pared de la habitación: "))
                                        if altoPared > altoTotal:
                                                print("Ingrese un valor válido. Su pared no puede superar el alto de la casa.")
                                        else:
                                                break
                                for k in range(len(habitaciones_x_1[j])-1):
                                        print(f"Ingrese las dimensiones de la pared {k+1} de la habitación {i+1}.")
                                        while True:
                                                largoPared=float(input("Ingrese el largo de las paredes de la habitación: "))
                                                if largoPared < 1.50 or largoPared > 100: #largo mínima a partir de un baño.
                                                        print("Ingrese medidas válidas según el código de edificación de la ciudad de Buenos Aires.")
                                                else:
                                                        areaPared=area(altoPared, largoPared)
                                                break
                                areasParedes2[j].append(areaPared)
#para ingresar puertas y ventanas
                                areasPuertas2=[[] for _ in range(habitaciones)]
                                while True:
                                        puertas=int(input(f"Cuántas puertas tiene la habitación {j+1}?"))
                                        if puertas > 10 or puertas < 0:
                                                print("Ingrese un valor válido. Tenga en cuenta que su habitación no pude tener más de 10 puertas.")
                                        elif puertas == 0:
                                                break
                                        else:
                                                altoPuerta=float(input("Ingrese el alto de su puerta"))
                                                if altoPuerta < 2:
                                                        print("Su puerta no debe ser menor de 2m")
                                                else:
                                                        anchoPuerta=float(input("Ingrese el ancho de las puertas: "))
                                                        if anchoPuerta < 0.62 or anchoPuerta > 1.30:
                                                                print("La puerta no debe medir menos de 0.62cm de ancho. ")
                                                        else:
                                                                areaPuertas=area(altoPuerta, anchoPuerta)*puertas
                                                                areasPuertas2[j].append(areaPuertas)
                                                                print("Ahora, los datos de las ventanas.")
                                                                break
                                while True:
                                        ventanas=int(input("¿Cuántas ventanas tiene la habitación?"))
                                        if ventanas < 0 or ventanas > 20:
                                                print("Ingrese valores válidos")
                                        else: #pido un solo tamaño tanto de puertas como de ventanas porque es lo ideal, lo simétrico. Son casas básicas, no exóticas.
                                                altoVentanas=float(input("Ingrese el alto de las ventanas."))
                                                if altoVentanas <= 0 or altoVentanas > altoPared:
                                                        print("Ingrese valores válidos. Tenga en cuenta que la ventana no puede superar el alto de la pared.")
                                                else:
                                                        anchoVentanas=float(input("Ingrese el ancho de la ventana: "))
                                                        if anchoVentanas < 0.35 or anchoVentanas > largoPared:
                                                                print("Ingrese valores válidos. Tenga en cuenta que la ventana no puede superar el largo de la pared.")
                                                        else:
                                                                areasVentanas2=[[] for _ in range(habitaciones)]
                                                                areaVentanas=area(altoVentanas, anchoVentanas)*ventanas
                                                                areasVentanas2[j].append(areaVentanas)
                                                                break
#calculo de area total de las paredes y pisos (después saco los volúmenes cuando esté en esa parte)
        if pisos == 1: #Si los espacios (áreas) cumplen con las normas, entonces la computadora muestra el plano. Sino, se cierra el programa.
                areaTotalPiso1=sum(areas[0])#áreas totales por piso
                if areaTotalPiso1 < 18:
                        print("Los datos ingresados son incorrectos. Según el código de edificación de la ciudad de Buenos Aires, si se trata de un monoambiente, el mismo no debe de ser menor a 18m2. Reinicie el programa e inténtelo nuevamente.")
                        sys.exit()  #para cerrar el programa automaticamente.
                else:
                        print("Estos son sus planos finales: ")
                        create_plano(habitaciones_x_1, habitaciones_y_1, title1)#llamamos a la función del gráfico (piso 1)
                areaParedesTotal1=recorrido_array_anidado_areas(areasParedes1)-(recorrido_array_anidado_areas(areasPuertas1)+recorrido_array_anidado_areas(areasVentanas1)) #se calcula el área total de las paredes restando puertas y ventanas. Pero de ellas tmb se sacó el área para calcular cargas.
        else:#piso2
                areaTotalPiso1=sum(areas[0])
                areaTotalPiso2=sum(areas[1])
                if areaTotalPiso1 < 18:
                        print("Los datos ingresados son incorrectos. Según el código de edificación de la ciudad de Buenos Aires, si se trata de un monoambiente, el mismo no debe de ser menor a 18m2. Reinicie el programa e inténtelo nuevamente.")
                        sys.exit()  #para cerrar el programa automaticamente.
                else:
                        print("Estos son sus planos finales: ")
                        create_plano(habitaciones_x_1, habitaciones_y_1, title1)
                        create_plano(habitaciones_x_2, habitaciones_y_2, title2)
                areaParedesTotal1=recorrido_array_anidado_areas(areasParedes1)-(recorrido_array_anidado_areas(areasPuertas1)+recorrido_array_anidado_areas(areasVentanas1)) #se calcula el área total de las paredes restando puertas y ventanas. Pero de ellas tmb se sacó el área para calcular cargas.
                areaParedesTotal2=recorrido_array_anidado_areas(areasParedes2)-(recorrido_array_anidado_areas(areasPuertas2)+recorrido_array_anidado_areas(areasVentanas2))
        #escalera. Se calcula el volumen para sumarlo al análisis de cargas.
        if pisos == 2: #armo otro if porque por alguna razón siempre que ponía este código en alguna parte donde hay un else para referirme al piso 2 o directamente el condicional piso == 2 algunas variables definidas previamente traen problemas, esta es la única solución que encontré.
                while True:
                        tipoEscalera=input("¿Su escalera es en forma de 'U' o 'L'? (si/no)")
                        if tipoEscalera.lower() == "si":
                                while True:
                                        cantTramos=int(input("¿Cuántos tramos tiene su escalera?"))
                                        if cantTramos < 0:
                                                print("La cantidad de tramos es inválida. Ingrese un valor correcto")
                                        else:
                                                while True:
                                                        anchoTramo=float(input("Ingrese el ancho del tramo"))
                                                        largoTramo=float(input("Ingrese el largo del tramo"))
                                                        altoTramo=float(input("Ingrese el alto del tramo"))
                                                        if anchoTramo < 0 or largoTramo < 0 or altoTramo < 0:
                                                                print("Ingrese un valor válido.")
                                                        else:
                                                                volTramo=volumen2(anchoTramo,largoTramo,altoTramo)
                                                                break
                                                break
                                volTotalEscalera=0
                                for _ in range(cantTramos):
                                        volTotalEscalera+=volTramo
                                break
                        elif tipoEscalera.lower() == "no":#escalera recta
                                while True:
                                        cantEscalones=int(input("Ingrese la cantidad de escalones de su escalera:"))
                                        anchoEscalon=float(input("Ingrese el ancho de cada escalón"))
                                        largoEscalon=float(input("Ingrese el largo de cada escalón"))
                                        altoEscalon=float(input("Ingrese el alto de cada escalón"))
                                        if anchoEscalon < 0 or largoEscalon <0 or altoEscalon < 0:
                                                print("Ingrese un valor válido.")
                                        else:
                                                volumenEscalon=volumen2(anchoEscalon,largoEscalon,altoEscalon)
                                                volTotalEscalera=0
                                                for _ in range(cantEscalones):
                                                        volTotalEscalera+=volumenEscalon #vol total escalera.
                                                break
                                break
                        else:
                                print("Ingrese una respuesta válida.")
        #CARGAS VIVAS: preguntas
        #carga personas
        print("Ya casi terminamos. Por favor, continúe respondiendo las siguientes preguntas.")
        while True:
                cantPersonas=int(input("¿Cuántas personas habitarán la casa de manera permanente?"))
                if cantPersonas < 0 or cantPersonas > 10: #pongo un máximo de 10 personas porque mi programa está dirigido a familias, si hay varias familias en un mismo terreno y son dos casas en una construcción, que vuelvan a usar el programa para calcular una casa por familia.
                        print("Ingrese valores válidos.")
                else:
                        break
        while True:
                mascotas=int(input("¿Tendrán mascotas en la casa? ¿Cuántas?"))
                if mascotas < 0 or mascotas > 5: #pongo un máximo de 10 personas porque mi programa está dirigido a familias, si hay varias familias en un mismo terreno y son dos casas en una construcción, que vuelvan a usar el programa para calcular una casa por familia.
                        print("Ingrese valores válidos.")
                elif mascotas == 0:
                        break
                else:
                        totalkgMascota=0
                        for i in range(mascotas):
                                while True:
                                        tamañoMascota=float(input(f"Mascota n°{i+1}, ¿Cuántos kilos pesa aproximadamente?"))
                                        if tamañoMascota < 0 or tamañoMascota > 20:
                                                ("Ingrese un peso válido")
                                        else:
                                                totalkgMascota+=tamañoMascota
                                                break
                break
        while True:
                sociales=int(input("¿La vivienda será utilizada también para reuniones o eventos sociales? \nSi es así, responda ¿cuántas personas se espera que asistan en promedio?\nSino, ingrese 0."))
                if sociales < 0 or sociales > 200: #pongo un máximo de 10 personas porque mi programa está dirigido a familias, si hay varias familias en un mismo terreno y son dos casas en una construcción, que vuelvan a usar el programa para calcular una casa por familia.
                        print("Ingrese valores válidos.")
                if sociales == 0:
                        print("La vivienda no se usará para eventos sociales.")
                        break
                else:
                        cantPersonas=+sociales
                        break
        while True:
                mobiliario=int(input("¿Tienen algún tipo de mobiliario o equipo pesado que ocupará la vivienda? \nSi es así, por favor proporcionar su peso aproximado.\nSino, ingrese 0."))
                if mobiliario == 0:
                        break
                else:
                        break
        #usaré un promedio de 70kg por persona
        kgCargaViva=(cantPersonas*70)+totalkgMascota+mobiliario

        print("A continuación, el programa calculará el presupuesto final de la obra. Por favor, elija una de las opciones:")
        print("1. Presupuesto básico.\n2. Presupuesto económico")
        option=int(input())
        while True:
                if option == 1:
                #1)) ANALISIS ESTRUCTURAL DE CARGAS CON PRESUPUESTO CARO
                        if pisos == 1:#ESTE CÁLCULO SE HACE EN EL CASO DE QUE LA CASA SEA DE 1 PISO
                        #TECHO
                                fuerzaViento=viento(zona,areaTotalPiso1,altoTotal)
                                fuerzaViento=conversor_n_a_kgf(fuerzaViento)
                                cantidadConcreto=cantConcreto(fuerzaViento,areaTotalPiso1)
                                pesoConcretoTecho=peso_concretoMezcla(cantidadConcreto)
                                precioConcreto=precio_concretoMezcla(cantidadConcreto)
                                cantLadrilloTecho=calc_ladrillos(areaTotalPiso1)
                                pesoLadrillos=ladrillos[0,4]*cantLadrilloTecho
                                precioLadrillos=ladrillos[2,4]*cantLadrilloTecho
                                perimetroTecho=perimetro(lados_piso1)
                                cantidad_fierros, peso_fierros=calc_fierros_y_peso(perimetroTecho)
                                precioFierros=cantidad_fierros*vigas[2,3]

                                for i in lados_piso1:
                                        ancho_vigueta=0.10  #ancho de la vigueta en metros
                                        espacio_entre_viguetas=0.40 #espacio entre vigueta y vigueta en metros (ladrillos)
                                        viguetas_mLineal=int(espacio_entre_viguetas/ancho_vigueta)/2
                                        if i[0] >= i[1]:
                                                cantViguetas=viguetas_mLineal*i[0]
                                                if i[1] > 4: #si el largo de la habitación es mayor a los 4 metros que puede cubrir la vigueta, entonces se deben comprar más viguetas
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                        else:
                                                cantViguetas=viguetas_mLineal*i[1]
                                                if i[0] > 4: #si el largo de la habitación es mayor a los 4 metros que puede cubrir la vigueta, entonces se deben comprar más viguetas
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra

                                precio_viguetas=cantViguetas*vigas[2][0]
                                pesoViguetas=cantViguetas*vigas[0][0]

                                #total peso y precio
                                pesoTotalTecho=pesoConcretoTecho+pesoLadrillos+peso_fierros+pesoViguetas
                                precioTotalTecho=precioConcreto+precioLadrillos+precioFierros+precio_viguetas

                        #PAREDES: la idea era seleccionar sólo las paredes externas para los ladrillos macizos (tmb podría ser portantes)y las paredes internas con ladrillos huecos pero no lo supe aplicar al código.
                                cantLadrillos_por_m2=ladrillosPared(ladrillos[3,0],ladrillos[4,0])
                                cantLadrillosPared=areaParedesTotal1*cantLadrillos_por_m2
                                peso_ladrillosPared=ladrillos[0,0]*cantLadrillosPared
                                precio_ladrillosPared=ladrillos[2,0]*cantLadrillosPared
                                m3_mortero=(0.015*2)*areaParedesTotal1
                                pesoTotalMortero, precioTotalMortero=mortero(m3_mortero)

                                #precio total y peso total
                                precioTotalParedes=precio_ladrillosPared+precioTotalMortero
                                pesoTotalParedes=pesoTotalMortero+peso_ladrillosPared

                        #COLUMNA
                                cantColumnas=len(habitaciones_x_1)-1 #indicamos que las habitaciones son la cantidad de vértices, esquinas.
                                altoColumna=altoTotal
                                #fc=pesoTotalTecho #fuerza de columna - fuerza de techo = 0, fc = ft
                                resistenciaHormigón=5098581#kgf7cm2
                                resistenciaHierro=20904182*2#*2 barras como máximo para comprar
                                resistenciaCol=resistenciaHormigón+resistenciaHierro
                                seccionCol=seccion_columna(pesoTotalTecho,resistenciaCol)/cantColumnas#calculamos la selección total que necesitamos para la columna, la dividimos en 4 pq las fuerzas irán hacia las 4 columnas.
                                colVolumen=volumen(seccionCol,altoColumna)

                                peso_ConcretoCol=peso_concretoMezcla(colVolumen)
                                precio_ConcretoCol=precio_concretoMezcla(colVolumen)
                                precio_hierros=vigas[2,3]

                                peso_col=peso_ConcretoCol+vigas[0,3]*2
                                precio_totalCol=precio_ConcretoCol+precio_hierros
                                fc=peso_col-pesoTotalTecho

                                #CIMIENTOS
                                cargaTotal=pesoTotalTecho+pesoTotalParedes+peso_col
                                zapatas=cantColumnas
                                #espesor = math.sqrt((carga_total * factor_seguridad) / (capacidad_suelo * coeficiente_distribucion))
                                espesorLosa=math.sqrt((cargaTotal*1.5)/(15295.743*0.5)) #coeficiente valor ficticio aproximado
                                precioZapata=zapatas*24.825
                                cantConcretoLosa=cantConcreto(cargaTotal,areaTotalPiso1)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoLosa)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoLosa)

                                precioTotalLosa=precioConcretoEP+precioZapata
# Zapata de 90x90 cm y talón de 10 cm con 9fe12 + 9fe12
# y Tronco de 1.00 m y apoyo de 20 cm con 4fe12 y estribos fe6 estándar cada 25 cm : peso aproximado 7850
                                #PRESUPUESTO FINAL!!
                                presupuesto=precioTotalTecho+precioTotalParedes+precio_totalCol+precioTotalLosa
                                tabla.field_names = ["Techo", "Paredes", "Columnas", "Cimiento", "Total"]
                                tabla.add_row(['{:.2f}'.format(precioTotalTecho),'{:.2f}'.format(precioTotalParedes),'{:.2f}'.format(precio_totalCol),'{:.2f}'.format(precioTotalLosa),'{:.2f}'.format(presupuesto)])
                                print(tabla)
                                print("Para una casa de un piso en la Ciudad Autónoma de Buenos Aires en la zona", lugar," el costo total de su construcción es de: $", '{:.2f}'.format(presupuesto))
                                break

                        else:#ESTE CÁLCULO ES EN EL CASO DE QUE LA CASA SEA DE 2 PISOS
                        #TECHO
                                fuerzaViento=viento(zona,areaTotalPiso2,altoTotal)
                                fuerzaViento=conversor_n_a_kgf(fuerzaViento)
                                cantidadConcreto=cantConcreto(fuerzaViento,areaTotalPiso2)
                                pesoConcretoTecho=peso_concretoMezcla(cantidadConcreto)
                                precioConcreto=precio_concretoMezcla(cantidadConcreto)
                                cantLadrilloTecho=calc_ladrillos(areaTotalPiso2)
                                pesoLadrillos=ladrillos[0,5]*cantLadrilloTecho
                                precioLadrillos=ladrillos[2,5]*cantLadrilloTecho
                                perimetroTecho=perimetro(lados_piso2)
                                cantidad_fierros, peso_fierros=calc_fierros_y_peso(perimetroTecho)
                                precioFierros=cantidad_fierros*vigas[2,3]

                                for i in lados_piso2:
                                        ancho_vigueta=0.10  #ancho de la vigueta en metros
                                        espacio_entre_viguetas=0.40 #espacio entre vigueta y vigueta en metros (ladrillos)
                                        viguetas_mLineal=int(espacio_entre_viguetas/ancho_vigueta)/2
                                        if i[0] >= i[1]:
                                                cantViguetas=viguetas_mLineal*i[0]
                                                if i[1] > 4: #si el largo de la habitación es mayor a los 4 metros que puede cubrir la vigueta, entonces se deben comprar más viguetas
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                        else:
                                                cantViguetas=viguetas_mLineal*i[1]
                                                if i[0] > 4: #si el largo de la habitación es mayor a los 4 metros que puede cubrir la vigueta, entonces se deben comprar más viguetas
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra

                                precio_viguetas=cantViguetas*vigas[2][0]
                                pesoViguetas=cantViguetas*vigas[0][0]

                                #total peso y precio
                                pesoTotalTecho=pesoConcretoTecho+pesoLadrillos+peso_fierros+pesoViguetas
                                precioTotalTecho=precioConcreto+precioLadrillos+precioFierros+precio_viguetas

                        #paredes
                                #PAREDES: la idea era seleccionar sólo las paredes externas para los ladrillos macizos (tmb podría ser portantes)y las paredes internas con ladrillos huecos pero no lo supe aplicar al código.
                                #PRIMER PISO
                                cantLadrillos_por_m2=ladrillosPared(ladrillos[3,0],ladrillos[4,0])
                                cantLadrillosPared=areaParedesTotal1*cantLadrillos_por_m2
                                peso_ladrillosPared=ladrillos[0,0]*cantLadrillosPared
                                precio_ladrillosPared=ladrillos[2,0]*cantLadrillosPared
                                m3_mortero=(0.015*2)*areaParedesTotal1
                                pesoTotalMortero, precioTotalMortero=mortero(m3_mortero)
                                #peso total primer piso y precio total primer piso
                                precio_TotalParedes_1piso=precio_ladrillosPared+precioTotalMortero
                                peso_TotalParedes_1piso=peso_ladrillosPared+pesoTotalMortero
                                #segundo piso
                                cantLadrillosPared2=areaParedesTotal2*cantLadrillos_por_m2
                                peso_ladrillosPared2=ladrillos[0,0]*cantLadrillosPared
                                precio_ladrillosPared2=ladrillos[2,0]*cantLadrillosPared
                                m3_mortero2=(0.015*2)*areaParedesTotal1
                                pesoTotalMortero2, precioTotalMortero2=mortero(m3_mortero)
                                #peso total primer piso y precio total primer piso
                                precio_TotalParedes_2piso=precio_ladrillosPared+precioTotalMortero
                                peso_TotalParedes_1piso=peso_ladrillosPared+pesoTotalMortero

                        #ENTREPISO
                                areaEntrePiso=areaTotalPiso1
                                cargasTotalesEP=kgCargaViva+peso_TotalParedes_1piso
                                cantConcretoPiso=cantConcreto(cargasTotalesEP,areaEntrePiso)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoPiso)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoPiso)
                                cargasTotalesEP+=pesoConcretoEP
                                momInercia=calc_inercia(0.30,0.30)#b y h de viga en cm
                                resistenciaVigas=momento_maximo(2549290,momInercia)#2549290kgf/m2 para la resistencia nominal, que es la resistencia aprox del acero normal
                                cantVigas=cargasTotalesEP/resistenciaVigas
                                precio_vigas=vigas[2,2]
                                peso_Vigas=cantVigas*vigas[0,2]
                                #totales
                                pesoTotalEP=pesoConcretoEP+peso_Vigas
                                precioTotalEp=precioConcretoEP+precio_vigas
                        #COLUMNA
                                cantColumnas=len(habitaciones_x_1)-1 #indicamos que las habitaciones son la cantidad de vértices, esquinas.
                                altoColumna=altoTotal
                                #fc=pesoTotalTecho #fuerza de columna - fuerza de techo = 0, fc = ft
                                resistenciaHormigón=5098581#kgf7cm2
                                resistenciaHierro=20904182*4#*2 barras como mmáximo para comprar
                                resistenciaCol=resistenciaHormigón+resistenciaHierro
                                seccionCol=seccion_columna(pesoTotalTecho,resistenciaCol)/cantColumnas#calculamos la selección total que necesitamos para la columna, la dividimos en 4 pq las fuerzas irán hacia las 4 columnas.
                                colVolumen=volumen(seccionCol,altoColumna)
                                peso_ConcretoCol=peso_concretoMezcla(colVolumen)
                                precio_ConcretoCol=precio_concretoMezcla(colVolumen)
                                precio_hierros=vigas[2,3]

                                peso_col=peso_ConcretoCol+vigas[0,3]*2
                                precio_totalCol=precio_ConcretoCol+precio_hierros
                                fc=peso_col-pesoTotalTecho

                        #CIMIENTOS
                                cargaTotal=pesoTotalTecho+peso_TotalParedes_1piso+peso_TotalParedes_1piso+pesoTotalEP+peso_col
                                zapatas=cantColumnas
                                #espesor = math.sqrt((carga_total * factor_seguridad) / (capacidad_suelo * coeficiente_distribucion))
                                espesorLosa=math.sqrt((cargaTotal*1.5)/(15295.743*0.5)) #coeficiente valor ficticio aproximado
                                precioZapata=zapatas*24.825
                                cantConcretoLosa=cantConcreto(cargaTotal,areaTotalPiso1)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoLosa)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoLosa)
                                precioTotalLosa=precioConcretoEP+precioZapata

                                presupuesto=precioTotalTecho+precio_TotalParedes_1piso+precio_TotalParedes_2piso+precio_totalCol+precioTotalEp+precioTotalLosa
                                precioTotalParedes2=precio_TotalParedes_1piso+precio_TotalParedes_2piso
                                tabla.field_names = ["Techo", "Paredes", "Columnas","Entrepiso", "Cimiento", "Total"]
                                tabla.add_row(['{:.2f}'.format(precioTotalTecho),'{:.2f}'.format(precioTotalParedes2),'{:.2f}'.format(precio_totalCol),'{:.2f}'.format(precioTotalEp),'{:.2f}'.format(precioTotalLosa),'{:.2f}'.format(presupuesto)])
                                print(tabla)
                                print("Para una casa de un piso en la Ciudad Autónoma de Buenos Aires en la zona", lugar," el costo total de su construcción es de: $", '{:.2f}'.format(presupuesto))
                                break

                elif option == 2:
                #2)) ANALISIS ESTRUCTURAL DE CARGAS CON PRESUPUESTO BARATO
                        if pisos == 1:#ESTE CÁLCULO SE HACE EN EL CASO DE QUE LA CASA SEA DE 1 PISO
                        #TECHO
                                fuerzaViento=viento(zona,areaTotalPiso1,altoTotal)
                                fuerzaViento=conversor_n_a_kgf(fuerzaViento)
                                cantidadConcreto=cantConcreto(fuerzaViento,areaTotalPiso1)
                                pesoConcretoTecho=peso_concretoMezcla(cantidadConcreto)
                                precioConcreto=precio_concretoMezcla(cantidadConcreto)
                                cantLadrilloTecho=calc_ladrillos(areaTotalPiso1)
                                pesoLadrillos=ladrillos[0,5]*cantLadrilloTecho
                                precioLadrillos=ladrillos[2,5]*cantLadrilloTecho
                                perimetroTecho=perimetro(lados_piso1)
                                cantidad_fierros, peso_fierros=calc_fierros_y_peso(perimetroTecho)
                                precioFierros=cantidad_fierros*vigas[2,3]

                                for i in lados_piso1:
                                        ancho_vigueta=0.10  #ancho de la vigueta en metros
                                        espacio_entre_viguetas=0.40 #espacio entre vigueta y vigueta en metros (ladrillos)
                                        viguetas_mLineal=int(espacio_entre_viguetas/ancho_vigueta)/2
                                        if i[0] >= i[1]:
                                                cantViguetas=viguetas_mLineal*i[0]
                                                if i[1] > 4: #si el largo de la habitación es mayor a los 4 metros que puede cubrir la vigueta, entonces se deben comprar más viguetas
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                        else:
                                                cantViguetas=viguetas_mLineal*i[1]
                                                if i[0] > 4: #si el largo de la habitación es mayor a los 4 metros que puede cubrir la vigueta, entonces se deben comprar más viguetas
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra

                                precio_viguetas=cantViguetas*vigas[2][0]
                                pesoViguetas=cantViguetas*vigas[0][0]

                                #total peso y precio
                                pesoTotalTecho=pesoConcretoTecho+pesoLadrillos+peso_fierros+pesoViguetas
                                precioTotalTecho=precioConcreto+precioLadrillos+precioFierros+precio_viguetas

                        #PAREDES: la idea era seleccionar sólo las paredes externas para los ladrillos macizos (tmb podría ser portantes)y las paredes internas con ladrillos huecos pero no lo supe aplicar al código.
                                cantLadrillos_por_m2=ladrillosPared(ladrillos[3,0],ladrillos[4,0])
                                cantLadrillosPared=areaParedesTotal1*cantLadrillos_por_m2
                                peso_ladrillosPared=ladrillos[0,2]*cantLadrillosPared
                                precio_ladrillosPared=ladrillos[2,2]*cantLadrillosPared
                                m3_mortero=(0.035*2)*areaParedesTotal1
                                pesoTotalMortero, precioTotalMortero=mortero(m3_mortero)

                                #precio total y peso total
                                precioTotalParedes=precio_ladrillosPared+precioTotalMortero
                                pesoTotalParedes=pesoTotalMortero+peso_ladrillosPared

                        #COLUMNA
                                cantColumnas=len(habitaciones_x_1)-1 #indicamos que las habitaciones son la cantidad de vértices, esquinas.
                                altoColumna=altoTotal
                                #fc=pesoTotalTecho #fuerza de columna - fuerza de techo = 0, fc = ft
                                resistenciaHormigón=5098581#kgf7cm2
                                resistenciaHierro=20904182*2#*2 barras como máximo para comprar
                                resistenciaCol=resistenciaHormigón+resistenciaHierro
                                seccionCol=seccion_columna(pesoTotalTecho,resistenciaCol)/cantColumnas#calculamos la selección total que necesitamos para la columna, la dividimos en 4 pq las fuerzas irán hacia las 4 columnas.
                                colVolumen=volumen(seccionCol,altoColumna)

                                peso_ConcretoCol=peso_concretoMezcla(colVolumen)
                                precio_ConcretoCol=precio_concretoMezcla(colVolumen)
                                precio_hierros=vigas[2,3]

                                peso_col=peso_ConcretoCol+vigas[0,3]*2
                                precio_totalCol=precio_ConcretoCol+precio_hierros
                                fc=peso_col-pesoTotalTecho

                                #CIMIENTOS
                                cargaTotal=pesoTotalTecho+pesoTotalParedes+peso_col
                                zapatas=cantColumnas
                                #espesor = math.sqrt((carga_total * factor_seguridad) / (capacidad_suelo * coeficiente_distribucion))
                                espesorLosa=math.sqrt((cargaTotal*1.5)/(15295.743*0.5)) #coeficiente valor ficticio aproximado
                                precioZapata=zapatas*24.825
                                cantConcretoLosa=cantConcreto(cargaTotal,areaTotalPiso1)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoLosa)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoLosa)

                                precioTotalLosa=precioConcretoEP+precioZapata
# Zapata de 90x90 cm y talón de 10 cm con 9fe12 + 9fe12
# y Tronco de 1.00 m y apoyo de 20 cm con 4fe12 y estribos fe6 estándar cada 25 cm : peso aproximado 7850
                                #PRESUPUESTO FINAL!!
                                presupuesto=precioTotalTecho+precioTotalParedes+precio_totalCol+precioTotalLosa
                                tabla.field_names = ["Techo", "Paredes", "Columnas", "Cimiento", "Total"]
                                tabla.add_row(['{:.2f}'.format(precioTotalTecho),'{:.2f}'.format(precioTotalParedes),'{:.2f}'.format(precio_totalCol),'{:.2f}'.format(precioTotalLosa),'{:.2f}'.format(presupuesto)])
                                print(tabla)
                                print("Para una casa de un piso en la Ciudad Autónoma de Buenos Aires en la zona", lugar," el costo total de su construcción es de: $", '{:.2f}'.format(presupuesto))
                                break

                        else:#ESTE CÁLCULO ES EN EL CASO DE QUE LA CASA SEA DE 2 PISOS
                        #TECHO
                                fuerzaViento=viento(zona,areaTotalPiso2,altoTotal)
                                fuerzaViento=conversor_n_a_kgf(fuerzaViento)
                                cantidadConcreto=cantConcreto(fuerzaViento,areaTotalPiso2)
                                pesoConcretoTecho=peso_concretoMezcla(cantidadConcreto)
                                precioConcreto=precio_concretoMezcla(cantidadConcreto)
                                cantLadrilloTecho=calc_ladrillos(areaTotalPiso2)
                                pesoLadrillos=ladrillos[0,5]*cantLadrilloTecho
                                precioLadrillos=ladrillos[2,5]*cantLadrilloTecho
                                perimetroTecho=perimetro(lados_piso2)
                                cantidad_fierros, peso_fierros=calc_fierros_y_peso(perimetroTecho)
                                precioFierros=cantidad_fierros*vigas[2,3]

                                for i in lados_piso2:
                                        ancho_vigueta=0.10  #ancho de la vigueta en metros
                                        espacio_entre_viguetas=0.40 #espacio entre vigueta y vigueta en metros (ladrillos)
                                        viguetas_mLineal=int(espacio_entre_viguetas/ancho_vigueta)/2
                                        if i[0] >= i[1]:
                                                cantViguetas=viguetas_mLineal*i[0]
                                                if i[1] > 4: #si el largo de la habitación es mayor a los 4 metros que puede cubrir la vigueta, entonces se deben comprar más viguetas
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                        else:
                                                cantViguetas=viguetas_mLineal*i[1]
                                                if i[0] > 4: #si el largo de la habitación es mayor a los 4 metros que puede cubrir la vigueta, entonces se deben comprar más viguetas
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra

                                precio_viguetas=cantViguetas*vigas[2][0]
                                pesoViguetas=cantViguetas*vigas[0][0]

                                #total peso y precio
                                pesoTotalTecho=pesoConcretoTecho+pesoLadrillos+peso_fierros+pesoViguetas
                                precioTotalTecho=precioConcreto+precioLadrillos+precioFierros+precio_viguetas

                        #paredes
                                #PAREDES: la idea era seleccionar sólo las paredes externas para los ladrillos macizos (tmb podría ser portantes)y las paredes internas con ladrillos huecos pero no lo supe aplicar al código.
                                #PRIMER PISO
                                cantLadrillos_por_m2=ladrillosPared(ladrillos[3,0],ladrillos[4,0])
                                cantLadrillosPared=areaParedesTotal1*cantLadrillos_por_m2
                                peso_ladrillosPared=ladrillos[0,2]*cantLadrillosPared
                                precio_ladrillosPared=ladrillos[2,2]*cantLadrillosPared
                                m3_mortero=(0.030*2)*areaParedesTotal1
                                pesoTotalMortero, precioTotalMortero=mortero(m3_mortero)
                                #peso total primer piso y precio total primer piso
                                precio_TotalParedes_1piso=precio_ladrillosPared+precioTotalMortero
                                peso_TotalParedes_1piso=peso_ladrillosPared+pesoTotalMortero
                                #segundo piso
                                cantLadrillosPared2=areaParedesTotal2*cantLadrillos_por_m2
                                peso_ladrillosPared2=ladrillos[0,1]*cantLadrillosPared
                                precio_ladrillosPared2=ladrillos[2,1]*cantLadrillosPared
                                m3_mortero2=(0.020*2)*areaParedesTotal1
                                pesoTotalMortero2, precioTotalMortero2=mortero(m3_mortero)
                                #peso total primer piso y precio total primer piso
                                precio_TotalParedes_2piso=precio_ladrillosPared+precioTotalMortero
                                peso_TotalParedes_1piso=peso_ladrillosPared+pesoTotalMortero

                        #ENTREPISO
                                areaEntrePiso=areaTotalPiso1
                                cargasTotalesEP=kgCargaViva+peso_TotalParedes_1piso
                                cantConcretoPiso=cantConcreto(cargasTotalesEP,areaEntrePiso)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoPiso)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoPiso)
                                cargasTotalesEP+=pesoConcretoEP
                                momInercia=calc_inercia(0.30,0.30)#b y h de viga en cm
                                resistenciaVigas=momento_maximo(2549290,momInercia)#2549290kgf/m2 para la resistencia nominal, que es la resistencia aprox del acero normal
                                cantVigas=cargasTotalesEP/resistenciaVigas
                                precio_vigas=vigas[2,2]
                                peso_Vigas=cantVigas*vigas[0,2]
                                #totales
                                pesoTotalEP=pesoConcretoEP+peso_Vigas
                                precioTotalEp=precioConcretoEP+precio_vigas
                        #COLUMNA
                                cantColumnas=len(habitaciones_x_1)-1 #indicamos que las habitaciones son la cantidad de vértices, esquinas.
                                altoColumna=altoTotal
                                #fc=pesoTotalTecho #fuerza de columna - fuerza de techo = 0, fc = ft
                                resistenciaHormigón=5098581#kgf7cm2
                                resistenciaHierro=20904182*4#*2 barras como mmáximo para comprar
                                resistenciaCol=resistenciaHormigón+resistenciaHierro
                                seccionCol=seccion_columna(pesoTotalTecho,resistenciaCol)/cantColumnas#calculamos la selección total que necesitamos para la columna, la dividimos en 4 pq las fuerzas irán hacia las 4 columnas.
                                colVolumen=volumen(seccionCol,altoColumna)
                                peso_ConcretoCol=peso_concretoMezcla(colVolumen)
                                precio_ConcretoCol=precio_concretoMezcla(colVolumen)
                                precio_hierros=vigas[2,3]

                                peso_col=peso_ConcretoCol+vigas[0,3]*2
                                precio_totalCol=precio_ConcretoCol+precio_hierros
                                fc=peso_col-pesoTotalTecho

                        #CIMIENTOS
                                cargaTotal=pesoTotalTecho+peso_TotalParedes_1piso+peso_TotalParedes_1piso+pesoTotalEP+peso_col
                                zapatas=cantColumnas
                                #espesor = math.sqrt((carga_total * factor_seguridad) / (capacidad_suelo * coeficiente_distribucion))
                                espesorLosa=math.sqrt((cargaTotal*1.5)/(15295.743*0.5)) #coeficiente valor ficticio aproximado
                                precioZapata=zapatas*24.825
                                cantConcretoLosa=cantConcreto(cargaTotal,areaTotalPiso1)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoLosa)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoLosa)
                                precioTotalLosa=precioConcretoEP+precioZapata

                                presupuesto=precioTotalTecho+precio_TotalParedes_1piso+precio_TotalParedes_2piso+precio_totalCol+precioTotalEp+precioTotalLosa
                                precioTotalParedes2=precio_TotalParedes_1piso+precio_TotalParedes_2piso
                                tabla.field_names = ["Techo", "Paredes", "Columnas","Entrepiso", "Cimiento", "Total"]
                                tabla.add_row(['{:.2f}'.format(precioTotalTecho),'{:.2f}'.format(precioTotalParedes2),'{:.2f}'.format(precio_totalCol),'{:.2f}'.format(precioTotalEp),'{:.2f}'.format(precioTotalLosa),'{:.2f}'.format(presupuesto)])
                                print(tabla)
                                print("Para una casa de un piso en la Ciudad Autónoma de Buenos Aires en la zona", lugar," el costo total de su construcción es de: $", '{:.2f}'.format(presupuesto))
                                break

                elif option not in (1,2):
                        print("Ingrese una opción correcta.")
else:
        print("Gracias por utilizar la herramienta!")

