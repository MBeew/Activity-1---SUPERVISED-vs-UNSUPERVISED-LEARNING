import pandas as pd
import numpy as np
import random

# Número de registros
n = 500  

# Variables demográficas
np.random.seed(42)
edades = np.random.randint(16, 30, n)  
generos = np.random.choice(["Masculino", "Femenino"], n)  
origen = np.random.choice(["Urbano", "Rural"], n)  

# Variables académicas
promedio_secundaria = np.round(np.random.normal(3.5, 0.5, n), 2)  
prueba_admision = np.random.randint(0, 100, n)  
nota_primer_semestre = np.round(np.random.normal(3.2, 0.7, n), 2)  

# Variables financieras
nivel_socioeconomico = np.random.choice(["Bajo", "Medio", "Alto"], n, p=[0.5, 0.3, 0.2])  
ayuda_financiera = np.random.choice(["Ninguna", "Beca", "Préstamo"], n, p=[0.4, 0.4, 0.2])  

# Variable objetivo (deserción)
desercion = np.random.choice(["Sí", "No"], n, p=[0.3, 0.7])  

# Construcción del DataFrame
df = pd.DataFrame({
    "Edad": edades,
    "Género": generos,
    "Lugar_Origen": origen,
    "Promedio_Secundaria": promedio_secundaria,
    "Prueba_Admision": prueba_admision,
    "Nota_Primer_Semestre": nota_primer_semestre,
    "Nivel_Socioeconomico": nivel_socioeconomico,
    "Ayuda_Financiera": ayuda_financiera,
    "Desercion": desercion
})

# Introducción de valores nulos aleatorios (~5%)
for col in df.columns:
    df.loc[df.sample(frac=0.05).index, col] = np.nan  

# Introducción de outliers
df.loc[random.sample(range(n), 5), "Edad"] = [50, 60, 70, 10, 80]  
df.loc[random.sample(range(n), 5), "Nota_Primer_Semestre"] = [0, 7, 8, 10, 15]  

# Guardar dataset
df.to_csv("dataset_desercion.csv", index=False)

print("✅ Dataset generado con éxito: dataset_desercion.csv")
