import numpy as np
import matplotlib.pyplot as plt

def cargar_datos(nombre_archivo):
    dias = []
    temperaturas = []
    radiaciones = []
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            datos = linea.strip().split(",")
            if len(datos) == 3:
                dias.append(int(datos[0]))
                temperaturas.append(float(datos[1]))
                radiaciones.append(float(datos[2]))
    dias = np.array(dias, dtype=int)
    temperaturas = np.array(temperaturas, dtype=float)
    radiaciones = np.array(radiaciones, dtype=float)
    return dias, temperaturas, radiaciones
def analizar_clima(dias, temperaturas, radiaciones):
    promedio_temp = np.mean(temperaturas)
    maxima_temp = np.max(temperaturas)
    promedio_rad = np.mean(radiaciones)
    posicion = np.argmax(temperaturas)
    dia_maximo = dias[posicion]
    print("Analisis del clima")
    print("Temperatura promedio:", promedio_temp, "°C")
    print("Temperatura maxima:", maxima_temp, "°C")
    print("Radiacion promedio:", promedio_rad, "W/m²")
    print("Dia de temperatura maxima:", dia_maximo)

def graficar_clima(dias, temperaturas, radiaciones):
    fig, (grafica1, grafica2) = plt.subplots(2, 1)
    grafica1.plot(dias, temperaturas, color="red", marker="o")
    grafica1.set_title("Registro Semanal de Temperatura")
    grafica1.set_ylabel("°C")
    grafica1.set_xlabel("Dia")
    grafica1.grid()
    grafica2.bar(dias, radiaciones, color="orange")
    grafica2.set_title("Radiacion Solar")
    grafica2.set_xlabel("Dia")
    grafica2.set_ylabel("W/m²")
    grafica2.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()
if __name__ == "__main__":
    dias, temperaturas, radiaciones = cargar_datos("datos_de_clima_hermosillo_ultimos_50_dias.txt")
    analizar_clima(dias, temperaturas, radiaciones)
    graficar_clima(dias, temperaturas, radiaciones)