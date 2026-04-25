import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.io as sio
import os

if not os.path.exists('imagenes'):
    os.makedirs('imagenes') 

class ArchivoCSV:
    def __init__(self, ruta):
       self.df = pd.read_csv(ruta)
    
    def info_basica(self):
           print("\nINFORMACION")
           print(self.df.info())
           print("\nDESCRIPCION")
           print(self.df.describe())   
           
    def set_fecha_index(self, columna_fecha):
        self.df[columna_fecha] = pd.to_datetime(self.df[columna_fecha])
        self.df.set_index(columna_fecha, inplace=True)  
        
    def graficos (self, columna): 
        fig, axs = plt.subplots(3, 1, figsize=(8, 10)) 
        
        self.df[columna].plot(ax=axs[0])
        axs[0].set_title("Plot")
        axs[0].set_xlabel("Tiempo")
        axs[0].set_ylabel(columna)
        axs[0].grid()
        
        self.df[columna].hist(ax=axs[1])
        axs[1].set_title("Boxplot")
        axs[1].girid()
        
        self.df.boxplot(column=columna, ax=axs[2])
        axs[2].set_title("Histograma")
        axs[2].grid()
        
        plt.tight_layout()
        plt.savefig(f"imagenes/grafico_{columna}.png")
        plt.show()
        
    def operaciones(self,col1 ,col2):
        self.df["apply"] = self.df[col1].apply(lambda x: x*2)
        self.df["map"] = self.df[col1].map(lambda x: x+5)
        self.df["suma"] = self.df[col1] + self.df[col2]
      
        print("\nOPERACIONES")
        print(self.df[["apply", "map", "suma"]].head())
        
    def remuestreo(self, columna):
        diario = self.df[columna].resample('D').mean()
        mensual = self.df[columna].resample('M').mean()
        trimestral = self.df[columna].resample('Q').mean()
        
        fig, axs = plt.subplots(3, 1, figsize=(8, 10))
        
        diario.plot(ax=axs[0])
        axs[0].set_title("Diario")
        axs[0].grid() 
        
        mensual.plot(ax=axs[1])
        axs[1].set_title("Mensual")
        axs[1].grid()
        
        trimestral.plot(ax=axs[2])
        axs[2].set_title("Trimestral")
        axs[2].grid()
        
        plt.tight_layout()
        plt.savefig(f"imagenes/remuestreo_{columna}.png")
        plt.show()
        
        
class ArchivoMAT:
    def __init__(self, ruta):
        self.ruta = ruta
        self.data = sio.loadmat(ruta)
    
    def mostrar_llaves(self):
        print("\nVARIABLES")
        print(sio.whosmat(self.ruta))
        
    def obtener_matriz(self):
        for key in self.data:
            if not key.startswith("__"):
                return self.data[key]
            
    def sumar_canales(self, matriz, c1, c2, c3, inicio, fin):
        matriz_2d = matriz.reshape(matriz.shape[0], -1)      
           
        s1 = matriz_2d[c1, inicio:fin]
        s2 = matriz_2d[c2, inicio:fin]
        s3 = matriz_2d[c3, inicio:fin]
        
        suma = s1 + s2 + s3
        
        t = np.linspace(0, (fin - inicio) / 1000, fin - inicio)
        
        fig, axs = plt.subplots(2, 1, figsize=(8, 8))
        
        axs[0].plot(t, s1, label="Canal 1")
        axs[0].plot(t, s2, label="Canal 2")
        axs[0].plot(t, s3, label="Canal 3")
        axs[0].set_title("Señales EEG")
        axs[0].set_xlabel("segundos")
        axs[0].set_ylabel("microvoltios")
        axs[0].legend()
        axs[0].grid()
        
        axs[1].plot(t, suma, color="black")
        axs[1].set_title("Suma de Canales EEG")
        axs[1].set_xlabel("segundos")
        axs[1].set_ylabel("microvoltios")
        axs[1].grid()
        
        plt.tight_layout()
        plt.savefig("imagenes/suma_canales.png")
        plt.show()   
        
    def estadisticas(self, matriz):
        promedio = np.mean(matriz, axis=0)
        std = np.std(matriz, axis=0)
        
        fig, axs = plt.subplots(2, 1, figsize=(8, 8)) 
        
        axs[0].stem(promedio)
        axs[0].set_title("Promedio")
        axs[0].grid()   
        
        axs[1].stem(std)
        axs[1].set_title("Desviación Estándar")
        axs[1].grid()
        
        plt.tight_layout()
        plt.savefig("imagenes/estadisticas.png")
        plt.show()    
        