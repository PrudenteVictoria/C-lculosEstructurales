import numpy as np
import matplotlib.pyplot as plt
import math
import sys
from prettytable import PrettyTable
tabla = PrettyTable()
def login ():
        intentos_max=5
        count=0 
        while count < intentos_max:
                count+=1 
                user=input("Ingrese su usuario: ")
                password=input("Ingrese su clave: ")
                if user == "alumno" and password == "cudi123": 
                        print("El inicio de sesión al sistema fue exitoso.")
                        return True 
                else:
                        print("El nombre de usuario o clave ingresados son incorrectos. Inténtelo nuevamente.")
                        print("Le quedan", intentos_max-count, "intentos.")
                if count == intentos_max:
                        print("Lo ha intentado muchas veces, su usuario fue bloqueado. ")
                        return False 
def add_coordenadas (x, y, num_habitacion, habitaciones_x_piso, habitaciones_y_piso):
        if (x < 0 or y < 0) or (x > 1000 or y > 1000):
                print("La coordenada ingresada está fuera del terreno, vuelva a intentarlo")
        else:
                habitaciones_x_piso[num_habitacion].append(x)
                habitaciones_y_piso[num_habitacion].append(y)
                return True
def create_plano(habitaciones_x, habitaciones_y, title):
        plt.figure(figsize=(8, 6))
        for i in range(len(habitaciones_x)): 
                if len(habitaciones_x[i]) > 0:
                        x_center = sum(habitaciones_x[i]) / len(habitaciones_x[i])
                        y_center = sum(habitaciones_y[i]) / len(habitaciones_y[i])
                        habitacion_label = f'Habitación {i + 1}' 
                        plt.text(x_center, y_center, habitacion_label, fontsize=10, ha='center', va='center')
                plt.plot(habitaciones_x[i], habitaciones_y[i], 'b-', label=f'Habitación {i + 1}') 
        plt.xlabel('Coordenada X')
        plt.ylabel('Coordenada Y')
        plt.title(title)
        plt.grid(True)
        plt.show()
def shoelace_funcion (habitaciones_x, habitaciones_y):
        n=len(habitaciones_x)
        determinante=0
        for i in range (n):
                determinante+=(habitaciones_x[i]*habitaciones_y[(i+1)%n])-(habitaciones_x[(i+1)%n]*habitaciones_y[i])
        return abs(determinante)/2
def area (h,L):
        area=h*L
        return area
def recorrido_array_anidado_areas (array):
        suma=0
        for habitacion in array:
                for dato in habitacion:
                        suma+= dato
        return suma
def volumen (area, espesor):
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
def conversor_n_a_kgf (newtons):
        kgf=newtons/9.80665
        return kgf
ladrillos=np.array([
        [1.7, 4.7, 5.6, 13.3, 0.92, 9.00],  
        [102.4, 16, 15, 12.5, 12, 7],  
        [56, 142, 248, 500, 302, 276],    
        [0.25,0.33,0.33,0.39,0,0],
        [0.12,0.18,0.18,0.19,0,0]
])
materiales=np.array([
        [1700, 30, 50, 1500],  
        [10566.41, 1889, 2962, 4276.90]  # 
])
vigas=np.array([
        [58, 8, 37.68, 2.6],  
        [4, 4.27, 6, 12],
        [5739, 2139, 9300, 1480]  
])
def viento(zona,areaTotalPiso,altoTotal):
        if zona == "1": 
                cd=0.8
                presionDinamica_qz=0.613*45.0**2*1.18*0.85*1.00*1
                fuerzaViento=presionDinamica_qz*areaTotalPiso*cd
                return fuerzaViento
        else:
                cd=0.6
                kz=2.01*(altoTotal/457)**(2/5)
                presionDinamica_qz=0.613*45.0**2*kz*0.85*1.00*1
                fuerzaViento=presionDinamica_qz*areaTotalPiso1*cd
                return fuerzaViento
def cantConcreto(fuerzaViento, areaTotalPiso):
        cantConcreto=(fuerzaViento/3187.1612)*areaTotalPiso
        return cantConcreto
def peso_concretoMezcla(cantidadConcreto):
        volCemento=(300/1400)*cantidadConcreto
        bolsas_cemento=(volCemento*1400)/30
        cantArena_m3=volCemento*2
        cantPiedra_m3=volCemento*3
        concreto_pesoCemento=bolsas_cemento*materiales[0,2]
        concreto_pesoArena=cantArena_m3*materiales[0,3]
        concreto_pesoPiedra=cantPiedra_m3*materiales[0,0]
        pesoTotalConcreto=concreto_pesoCemento+concreto_pesoArena+concreto_pesoPiedra
        return pesoTotalConcreto
def precio_concretoMezcla(cantidadConcreto):
        volCemento=(300/1400)*cantidadConcreto
        bolsas_cemento=(volCemento*1400)/30
        cantArena_m3=volCemento*2
        cantPiedra_m3=volCemento*3
        concreto_precioCemento=bolsas_cemento*materiales[1,2]
        concreto_precioArena=cantArena_m3*materiales[1,3]
        concreto_precioPiedra=cantPiedra_m3*materiales[1,0]
        precioConcreto=concreto_precioCemento+concreto_precioArena+concreto_precioPiedra
        return precioConcreto
def calc_ladrillos(areaTotalPiso):
        cantLadrilloTecho=ladrillos[1,5]*areaTotalPiso 
        return cantLadrilloTecho
def perimetro(lados_piso):
        sumaPer=0
        for habitacion in lados_piso:
                perimetro=sum(habitacion)*2
                sumaPer+=perimetro
        return sumaPer
def calc_fierros_y_peso(perimetro):
        largo_fierro=vigas[1,3] 
        cantidad_fierros=(perimetro*4)/largo_fierro 
        peso_total=cantidad_fierros*vigas[0,3]*largo_fierro 
        return cantidad_fierros, peso_total
def seccion_columna(resistencia_requerida,resistencia_material):
        area=resistencia_requerida/resistencia_material
        return area
def ladrillosPared(largo_ladrillos,alto_ladrillos):
        l=largo_ladrillos
        ejmh=0.015#aprox
        a=alto_ladrillos
        ejmv=ejmh
        cl=1/((l+ejmh)*(a+ejmv))
        return cl
def mortero(m3_mortero):
        volCemento=(300/1400)*m3_mortero
        bolsas_cemento=(volCemento*1400)/30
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
def calcular_cantidad_vigas(carga_total,resistencia_viga):
        numvigas=carga_total/resistencia_viga
        return numvigas
def calc_inercia(b,h):
        i=(b*(h**3))/12
        return i
def momento_maximo(resistenciaNominal,momentoInercia):
        momento_máximo=(resistenciaNominal*momentoInercia)/1.5
        return momento_máximo
title="BIENVENIDOS AL PROGRAMA DE CONSTRUCCION DE VIVIENDA DE LA CIUDAD DE BUENOS AIRES"
marco="-"*len(title)
print(marco)
print(title)
print(marco)
verificacion=True
if login(): 
        print("Por favor, responda el siguiente cuestionario.")
        while verificacion:
                confirmacion=input("¿Es su obra la construcción de una casa habitación o vivienda?")
                if confirmacion.lower() == "no":
                        print("Lo sentimos, este programa no satisfará sus necesidades. Intente con otro programa.")
                        verificacion=False 
                elif confirmacion.lower() == "si":
                        verificacion=10
                        break
                else:
                        print('Respuesta inválida. Por favor, ingrese "si" o "no"')
if verificacion == 10:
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
                print("1. Un piso \n2. Dos pisos")
                try:
                        pisos=int(input())
                        if pisos not in (1,2):
                                print("El programa está desarrollado para la construcción de viviendas de uno o dos pisos.")
                        elif pisos == 1:
                                habitaciones_x_1=[[],[],[],[]] 
                                habitaciones_y_1=[[],[],[],[]]
                                break
                        else:# Pisos == 2
                                habitaciones_x_1=[[],[],[],[]] 
                                habitaciones_y_1=[[],[],[],[]]

                                habitaciones_x_2=[[],[],[],[]]
                                habitaciones_y_2=[[],[],[],[]]
                                break
                except ValueError:
                        print("Ingrese una opción válida. Debe ser un número entero (1 o 2).")
        print("Ingrese las dimensiones de su vivienda.")
        while True:
                if pisos == 1:
                        altoTotal=float(input("Ingrese el alto de la vivienda:"))
                if pisos == 2:
                        alto_piso1=float(input("Ingrese el alto del primer piso:"))
                        alto_piso2=float(input("Ingrese el alto del segundo piso:"))
                        altoTotal= alto_piso1+alto_piso2
                if (altoTotal or alto_piso1 or alto_piso2) < 2.60: 
                        print("La altura debe ser mayor a 2.60 mts. Por favor, ingrese valores válido.")
                elif altoTotal > 9: 
                        print("La altura de un piso no debe superar los 9 m. Vuelva a ingresar los datos")
                else:
                        break
        areas=[[],[]]
        for i in range(pisos):
                title1="Plano de la Casa - Primer piso"
                title2="Plano de la Casa - Segundo piso"
                while True:
                        habitaciones=int(input(f"Ingrese la cantidad de habitaciones que tendrá en el piso {i+1}: "))
                        if habitaciones < 1 or habitaciones > 4:
                                print("Ingrese un valor válido. El programa construye hasta 4 habitaciones.")
                        else:
                                break
                if i == 0:
                        areasParedes1=[[] for _ in range(habitaciones)]
                if i == 1:
                        areasParedes1=[[] for _ in range(habitaciones)]
                        areasParedes2=[[] for _ in range(habitaciones)]
                        lados_piso2=[[] for _ in range(habitaciones)]
                        lados_piso1=[[] for _ in range(habitaciones)]
                areasPuertas1=[[] for _ in range(habitaciones)]
                for j in range(habitaciones):
                        print("Sus habitaciones serán", habitaciones,". Ingrese correctamente las coordenadas necesarias para la habitación número",j+1,"del piso", i+1, "(recuerde la numeración de las habitaciones): ")
                        print("Tenga en cuenta que las coordenadas deben ser ingresadas en orden, es decir, debe haber una unión entre una coordenada y la otra. ")
                        if i == 0: 
                                while True: 
                                        try:
                                                option=int(input("1. Agregar nueva coordenada.\n0. Salir"))
                                                if option == 1:
                                                        posicion1=-1
                                                        x=float(input("Ingrese el valor de x para un punto determinado: "))
                                                        y=float(input("Ingrese el valor de y para un punto determinado: "))
                                                        if add_coordenadas(x,y,j,habitaciones_x_1,habitaciones_y_1):
                                                                posicion1+=1
                                                elif option == 0: 
                                                        if (habitaciones_x_1[j][0] == habitaciones_x_1[j][posicion1-1]) and (habitaciones_y_1[j][0] == habitaciones_y_1[j][posicion1-1]): #Si se da la igualdad se sigue con la herramienta.
                                                                break
                                                        else: 
                                                                print("Para terminar la habitación, el primer vértice de la habitación ingresado debe ser igual al último para cerrar el polígono y poder sacar su área. Vuelva a ingresar los vértices nuevamente.")
                                                                habitaciones_x_1[j]=[]
                                                                habitaciones_y_1[j]=[]
                                                                posicion1=-1
                                                elif option not in (1,0):
                                                        print("Ingrese una opción válida.")
                                        except ValueError:
                                                print("Ingrese una opción válida. Debe ser un número entero (1 o 2).")
                                print(f"Ingreso de datos para habitación número {j+1} exitoso. ")
                                lado1=calcular_distancia(habitaciones_x_1[j][0], habitaciones_y_1[j][0], habitaciones_x_1[j][1], habitaciones_y_1[j][1])
                                lado2=calcular_distancia(habitaciones_x_1[j][1], habitaciones_y_1[j][1], habitaciones_x_1[j][2], habitaciones_y_1[j][2])
                                lados_piso1[j].append(lado1)
                                lados_piso1[j].append(lado2)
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
                                                if largoPared < 1.50 or largoPared > 100: 
                                                        print("Ingrese medidas válidas según el código de edificación de la ciudad de Buenos Aires.")
                                                else:
                                                        areaPared=area(altoPared, largoPared)
                                                break
                                areasParedes1[j].append(areaPared)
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
                                        if ventanas < 0 or ventanas > 6:
                                                print("Ingrese valores válidos")
                                        else: 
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
                                areaHabitacion=(shoelace_funcion(habitaciones_x_1[j],habitaciones_y_1[j]))
                                areas[i].append(areaHabitacion)
                        if i == 1: 
                                areaParedes=0
                                while True:
                                        try:
                                                option=int(input("1. Agregar nueva coordenada.\n0. Salir"))
                                                if option == 1:
                                                        posicion2=-1
                                                        x=float(input("Ingrese el valor de x para un punto determinado: "))
                                                        y=float(input("Ingrese el valor de y para un punto determinado: "))
                                                        if add_coordenadas(x,y,j,habitaciones_x_2,habitaciones_y_2):
                                                                posicion2+=1
                                                if option == 0: 
                                                        if (habitaciones_x_2[j][0] == habitaciones_x_2[j][posicion2-1]) and (habitaciones_y_2[j][0] == habitaciones_y_2[j][posicion2-1]):
                                                                break
                                                        else: 
                                                                print("Para terminar la habitación, el primer vértice de la habitación ingresado debe ser igual al último para cerrar el polígono y poder sacar su área. Vuelva a ingresar los vértices nuevamente.")
                                                                habitaciones_x_1[j]=[]
                                                                habitaciones_y_1[j]=[]
                                                                posicion2=-1
                                                elif option not in (1,0):
                                                        print("Ingrese una opción válida.")
                                        except ValueError:
                                                print("Ingrese una opción válida. Debe ser un número entero (1 o 2).")
                                lado1=calcular_distancia(habitaciones_x_2[j][0],habitaciones_y_2[j][0],habitaciones_x_2[j][1],habitaciones_y_2[j][1])
                                lado2=calcular_distancia(habitaciones_x_2[j][1],habitaciones_y_2[j][1],habitaciones_x_2[j][2],habitaciones_y_2[j][2])
                                lados_piso2[j].append(lado1)
                                lados_piso2[j].append(lado2)
                                areaHabitacion=(shoelace_funcion(habitaciones_x_2[j],habitaciones_y_2[j]))
                                areas[i].append(areaHabitacion)
                                print(f"Ingreso de datos para habitación número {j+1} exitoso. ")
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
                                        else: 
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
        if pisos == 1: 
                areaTotalPiso1=sum(areas[0])
                if areaTotalPiso1 < 18:
                        print("Los datos ingresados son incorrectos. Según el código de edificación de la ciudad de Buenos Aires, si se trata de un monoambiente, el mismo no debe de ser menor a 18m2. Reinicie el programa e inténtelo nuevamente.")
                        sys.exit() 
                else:
                        print("Estos son sus planos finales: ")
                        create_plano(habitaciones_x_1, habitaciones_y_1, title1)
                areaParedesTotal1=recorrido_array_anidado_areas(areasParedes1)-(recorrido_array_anidado_areas(areasPuertas1)+recorrido_array_anidado_areas(areasVentanas1)) 
        else:
                areaTotalPiso1=sum(areas[0])
                areaTotalPiso2=sum(areas[1])
                if areaTotalPiso1 < 18:
                        print("Los datos ingresados son incorrectos. Según el código de edificación de la ciudad de Buenos Aires, si se trata de un monoambiente, el mismo no debe de ser menor a 18m2. Reinicie el programa e inténtelo nuevamente.")
                        sys.exit()  
                else:
                        print("Estos son sus planos finales: ")
                        create_plano(habitaciones_x_1, habitaciones_y_1, title1)
                        create_plano(habitaciones_x_2, habitaciones_y_2, title2)
                areaParedesTotal1=recorrido_array_anidado_areas(areasParedes1)-(recorrido_array_anidado_areas(areasPuertas1)+recorrido_array_anidado_areas(areasVentanas1)) 
                areaParedesTotal2=recorrido_array_anidado_areas(areasParedes2)-(recorrido_array_anidado_areas(areasPuertas2)+recorrido_array_anidado_areas(areasVentanas2))
        if pisos == 2: 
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
                        elif tipoEscalera.lower() == "no":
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
                                                        volTotalEscalera+=volumenEscalon 
                                                break
                                break
                        else:
                                print("Ingrese una respuesta válida.")
        print("Ya casi terminamos. Por favor, continúe respondiendo las siguientes preguntas.")
        while True:
                cantPersonas=int(input("¿Cuántas personas habitarán la casa de manera permanente?"))
                if cantPersonas < 0 or cantPersonas > 10: 
                        print("Ingrese valores válidos.")
                else:
                        break
        while True:
                mascotas=int(input("¿Tendrán mascotas en la casa? ¿Cuántas?"))
                if mascotas < 0 or mascotas > 5: 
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
                if sociales < 0 or sociales > 200:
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
        kgCargaViva=(cantPersonas*70)+totalkgMascota+mobiliario
        print("A continuación, el programa calculará el presupuesto final de la obra. Por favor, elija una de las opciones:")
        print("1. Presupuesto básico.\n2. Presupuesto económico")
        option=int(input())
        while True:
                if option == 1:
                        if pisos == 1:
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
                                        ancho_vigueta=0.10  
                                        espacio_entre_viguetas=0.40 
                                        viguetas_mLineal=int(espacio_entre_viguetas/ancho_vigueta)/2
                                        if i[0] >= i[1]:
                                                cantViguetas=viguetas_mLineal*i[0]
                                                if i[1] > 4: 
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                        else:
                                                cantViguetas=viguetas_mLineal*i[1]
                                                if i[0] > 4: 
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                precio_viguetas=cantViguetas*vigas[2][0]
                                pesoViguetas=cantViguetas*vigas[0][0]
                                pesoTotalTecho=pesoConcretoTecho+pesoLadrillos+peso_fierros+pesoViguetas
                                precioTotalTecho=precioConcreto+precioLadrillos+precioFierros+precio_viguetas
                                cantLadrillos_por_m2=ladrillosPared(ladrillos[3,0],ladrillos[4,0])
                                cantLadrillosPared=areaParedesTotal1*cantLadrillos_por_m2
                                peso_ladrillosPared=ladrillos[0,0]*cantLadrillosPared
                                precio_ladrillosPared=ladrillos[2,0]*cantLadrillosPared
                                m3_mortero=(0.015*2)*areaParedesTotal1
                                pesoTotalMortero, precioTotalMortero=mortero(m3_mortero)
                                precioTotalParedes=precio_ladrillosPared+precioTotalMortero
                                pesoTotalParedes=pesoTotalMortero+peso_ladrillosPared
                                cantColumnas=len(habitaciones_x_1)-1 
                                altoColumna=altoTotal
                                resistenciaHormigón=5098581
                                resistenciaHierro=20904182*2
                                resistenciaCol=resistenciaHormigón+resistenciaHierro
                                seccionCol=seccion_columna(pesoTotalTecho,resistenciaCol)/cantColumnas
                                colVolumen=volumen(seccionCol,altoColumna)
                                peso_ConcretoCol=peso_concretoMezcla(colVolumen)
                                precio_ConcretoCol=precio_concretoMezcla(colVolumen)
                                precio_hierros=vigas[2,3]
                                peso_col=peso_ConcretoCol+vigas[0,3]*2
                                precio_totalCol=precio_ConcretoCol+precio_hierros
                                fc=peso_col-pesoTotalTecho
                                cargaTotal=pesoTotalTecho+pesoTotalParedes+peso_col
                                zapatas=cantColumnas
                                espesorLosa=math.sqrt((cargaTotal*1.5)/(15295.743*0.5))
                                precioZapata=zapatas*24.825
                                cantConcretoLosa=cantConcreto(cargaTotal,areaTotalPiso1)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoLosa)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoLosa)

                                precioTotalLosa=precioConcretoEP+precioZapata
                                presupuesto=precioTotalTecho+precioTotalParedes+precio_totalCol+precioTotalLosa
                                tabla.field_names = ["Techo", "Paredes", "Columnas", "Cimiento", "Total"]
                                tabla.add_row(['{:.2f}'.format(precioTotalTecho),'{:.2f}'.format(precioTotalParedes),'{:.2f}'.format(precio_totalCol),'{:.2f}'.format(precioTotalLosa),'{:.2f}'.format(presupuesto)])
                                print(tabla)
                                print("Para una casa de un piso en la Ciudad Autónoma de Buenos Aires en la zona", lugar," el costo total de su construcción es de: $", '{:.2f}'.format(presupuesto))
                                break
                        else:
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
                                        ancho_vigueta=0.10  
                                        espacio_entre_viguetas=0.40 
                                        viguetas_mLineal=int(espacio_entre_viguetas/ancho_vigueta)/2
                                        if i[0] >= i[1]:
                                                cantViguetas=viguetas_mLineal*i[0]
                                                if i[1] > 4: 
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                        else:
                                                cantViguetas=viguetas_mLineal*i[1]
                                                if i[0] > 4: 
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                precio_viguetas=cantViguetas*vigas[2][0]
                                pesoViguetas=cantViguetas*vigas[0][0]
                                pesoTotalTecho=pesoConcretoTecho+pesoLadrillos+peso_fierros+pesoViguetas
                                precioTotalTecho=precioConcreto+precioLadrillos+precioFierros+precio_viguetas
                                cantLadrillos_por_m2=ladrillosPared(ladrillos[3,0],ladrillos[4,0])
                                cantLadrillosPared=areaParedesTotal1*cantLadrillos_por_m2
                                peso_ladrillosPared=ladrillos[0,0]*cantLadrillosPared
                                precio_ladrillosPared=ladrillos[2,0]*cantLadrillosPared
                                m3_mortero=(0.015*2)*areaParedesTotal1
                                pesoTotalMortero, precioTotalMortero=mortero(m3_mortero)
                                precio_TotalParedes_1piso=precio_ladrillosPared+precioTotalMortero
                                peso_TotalParedes_1piso=peso_ladrillosPared+pesoTotalMortero
                                cantLadrillosPared2=areaParedesTotal2*cantLadrillos_por_m2
                                peso_ladrillosPared2=ladrillos[0,0]*cantLadrillosPared
                                precio_ladrillosPared2=ladrillos[2,0]*cantLadrillosPared
                                m3_mortero2=(0.015*2)*areaParedesTotal1
                                pesoTotalMortero2, precioTotalMortero2=mortero(m3_mortero)
                                precio_TotalParedes_2piso=precio_ladrillosPared+precioTotalMortero
                                peso_TotalParedes_1piso=peso_ladrillosPared+pesoTotalMortero
                                areaEntrePiso=areaTotalPiso1
                                cargasTotalesEP=kgCargaViva+peso_TotalParedes_1piso
                                cantConcretoPiso=cantConcreto(cargasTotalesEP,areaEntrePiso)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoPiso)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoPiso)
                                cargasTotalesEP+=pesoConcretoEP
                                momInercia=calc_inercia(0.30,0.30)
                                resistenciaVigas=momento_maximo(2549290,momInercia)
                                cantVigas=cargasTotalesEP/resistenciaVigas
                                precio_vigas=vigas[2,2]
                                peso_Vigas=cantVigas*vigas[0,2]
                                pesoTotalEP=pesoConcretoEP+peso_Vigas
                                precioTotalEp=precioConcretoEP+precio_vigas
                                cantColumnas=len(habitaciones_x_1)-1 
                                altoColumna=altoTotal
                                resistenciaHormigón=5098581
                                resistenciaHierro=20904182*4
                                resistenciaCol=resistenciaHormigón+resistenciaHierro
                                seccionCol=seccion_columna(pesoTotalTecho,resistenciaCol)/cantColumnas
                                peso_ConcretoCol=peso_concretoMezcla(colVolumen)
                                precio_ConcretoCol=precio_concretoMezcla(colVolumen)
                                precio_hierros=vigas[2,3]
                                peso_col=peso_ConcretoCol+vigas[0,3]*2
                                precio_totalCol=precio_ConcretoCol+precio_hierros
                                fc=peso_col-pesoTotalTecho
                                cargaTotal=pesoTotalTecho+peso_TotalParedes_1piso+peso_TotalParedes_1piso+pesoTotalEP+peso_col
                                zapatas=cantColumnas
                                espesorLosa=math.sqrt((cargaTotal*1.5)/(15295.743*0.5)) 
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
                        if pisos == 1:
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
                                        ancho_vigueta=0.10  
                                        espacio_entre_viguetas=0.40 
                                        viguetas_mLineal=int(espacio_entre_viguetas/ancho_vigueta)/2
                                        if i[0] >= i[1]:
                                                cantViguetas=viguetas_mLineal*i[0]
                                                if i[1] > 4: 
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                        else:
                                                cantViguetas=viguetas_mLineal*i[1]
                                                if i[0] > 4: 
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                precio_viguetas=cantViguetas*vigas[2][0]
                                pesoViguetas=cantViguetas*vigas[0][0]
                                pesoTotalTecho=pesoConcretoTecho+pesoLadrillos+peso_fierros+pesoViguetas
                                precioTotalTecho=precioConcreto+precioLadrillos+precioFierros+precio_viguetas
                                cantLadrillosPared=areaParedesTotal1*cantLadrillos_por_m2
                                peso_ladrillosPared=ladrillos[0,2]*cantLadrillosPared
                                precio_ladrillosPared=ladrillos[2,2]*cantLadrillosPared
                                m3_mortero=(0.035*2)*areaParedesTotal1
                                pesoTotalMortero, precioTotalMortero=mortero(m3_mortero)
                                precioTotalParedes=precio_ladrillosPared+precioTotalMortero
                                pesoTotalParedes=pesoTotalMortero+peso_ladrillosPared
                                cantColumnas=len(habitaciones_x_1)-1 
                                altoColumna=altoTotal
                                resistenciaHormigón=5098581
                                resistenciaHierro=20904182*2
                                resistenciaCol=resistenciaHormigón+resistenciaHierro
                                seccionCol=seccion_columna(pesoTotalTecho,resistenciaCol)/cantColumnas
                                colVolumen=volumen(seccionCol,altoColumna)
                                peso_ConcretoCol=peso_concretoMezcla(colVolumen)
                                precio_ConcretoCol=precio_concretoMezcla(colVolumen)
                                precio_hierros=vigas[2,3]
                                peso_col=peso_ConcretoCol+vigas[0,3]*2
                                precio_totalCol=precio_ConcretoCol+precio_hierros
                                fc=peso_col-pesoTotalTecho
                                cargaTotal=pesoTotalTecho+pesoTotalParedes+peso_col
                                zapatas=cantColumnas
                                espesorLosa=math.sqrt((cargaTotal*1.5)/(15295.743*0.5))
                                precioZapata=zapatas*24.825
                                cantConcretoLosa=cantConcreto(cargaTotal,areaTotalPiso1)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoLosa)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoLosa)
                                precioTotalLosa=precioConcretoEP+precioZapata
                                presupuesto=precioTotalTecho+precioTotalParedes+precio_totalCol+precioTotalLosa
                                tabla.field_names = ["Techo", "Paredes", "Columnas", "Cimiento", "Total"]
                                tabla.add_row(['{:.2f}'.format(precioTotalTecho),'{:.2f}'.format(precioTotalParedes),'{:.2f}'.format(precio_totalCol),'{:.2f}'.format(precioTotalLosa),'{:.2f}'.format(presupuesto)])
                                print(tabla)
                                print("Para una casa de un piso en la Ciudad Autónoma de Buenos Aires en la zona", lugar," el costo total de su construcción es de: $", '{:.2f}'.format(presupuesto))
                                break
                        else:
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
                                        ancho_vigueta=0.10  
                                        espacio_entre_viguetas=0.40 
                                        viguetas_mLineal=int(espacio_entre_viguetas/ancho_vigueta)/2
                                        if i[0] >= i[1]:
                                                cantViguetas=viguetas_mLineal*i[0]
                                                if i[1] > 4: 
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                        else:
                                                cantViguetas=viguetas_mLineal*i[1]
                                                if i[0] > 4: 
                                                        viguetasExtra=cantViguetas*2
                                                        cantViguetas+=viguetasExtra
                                precio_viguetas=cantViguetas*vigas[2][0]
                                pesoViguetas=cantViguetas*vigas[0][0]
                                pesoTotalTecho=pesoConcretoTecho+pesoLadrillos+peso_fierros+pesoViguetas
                                precioTotalTecho=precioConcreto+precioLadrillos+precioFierros+precio_viguetas
                                cantLadrillos_por_m2=ladrillosPared(ladrillos[3,0],ladrillos[4,0])
                                cantLadrillosPared=areaParedesTotal1*cantLadrillos_por_m2
                                peso_ladrillosPared=ladrillos[0,2]*cantLadrillosPared
                                precio_ladrillosPared=ladrillos[2,2]*cantLadrillosPared
                                m3_mortero=(0.030*2)*areaParedesTotal1
                                pesoTotalMortero, precioTotalMortero=mortero(m3_mortero)
                                precio_TotalParedes_1piso=precio_ladrillosPared+precioTotalMortero
                                peso_TotalParedes_1piso=peso_ladrillosPared+pesoTotalMortero
                                cantLadrillosPared2=areaParedesTotal2*cantLadrillos_por_m2
                                peso_ladrillosPared2=ladrillos[0,1]*cantLadrillosPared
                                precio_ladrillosPared2=ladrillos[2,1]*cantLadrillosPared
                                m3_mortero2=(0.020*2)*areaParedesTotal1
                                pesoTotalMortero2, precioTotalMortero2=mortero(m3_mortero)
                                precio_TotalParedes_2piso=precio_ladrillosPared+precioTotalMortero
                                peso_TotalParedes_1piso=peso_ladrillosPared+pesoTotalMortero
                                areaEntrePiso=areaTotalPiso1
                                cargasTotalesEP=kgCargaViva+peso_TotalParedes_1piso
                                cantConcretoPiso=cantConcreto(cargasTotalesEP,areaEntrePiso)
                                pesoConcretoEP=peso_concretoMezcla(cantConcretoPiso)
                                precioConcretoEP=precio_concretoMezcla(cantConcretoPiso)
                                cargasTotalesEP+=pesoConcretoEP
                                momInercia=calc_inercia(0.30,0.30)
                                resistenciaVigas=momento_maximo(2549290,momInercia)
                                cantVigas=cargasTotalesEP/resistenciaVigas
                                precio_vigas=vigas[2,2]
                                peso_Vigas=cantVigas*vigas[0,2]
                                pesoTotalEP=pesoConcretoEP+peso_Vigas
                                precioTotalEp=precioConcretoEP+precio_vigas
                                cantColumnas=len(habitaciones_x_1)-1 
                                altoColumna=altoTotal
                                resistenciaHormigón=5098581
                                resistenciaHierro=20904182*4
                                resistenciaCol=resistenciaHormigón+resistenciaHierro
                                seccionCol=seccion_columna(pesoTotalTecho,resistenciaCol)/cantColumnas
                                colVolumen=volumen(seccionCol,altoColumna)
                                peso_ConcretoCol=peso_concretoMezcla(colVolumen)
                                precio_ConcretoCol=precio_concretoMezcla(colVolumen)
                                precio_hierros=vigas[2,3]
                                peso_col=peso_ConcretoCol+vigas[0,3]*2
                                precio_totalCol=precio_ConcretoCol+precio_hierros
                                fc=peso_col-pesoTotalTecho
                                cargaTotal=pesoTotalTecho+peso_TotalParedes_1piso+peso_TotalParedes_1piso+pesoTotalEP+peso_col
                                zapatas=cantColumnas
                                espesorLosa=math.sqrt((cargaTotal*1.5)/(15295.743*0.5)) 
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