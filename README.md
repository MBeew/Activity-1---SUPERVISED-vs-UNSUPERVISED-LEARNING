# Dataset Sintético de Deserción Estudiantil

Este dataset fue generado artificialmente con fines académicos para simular el caso de predicción de deserción estudiantil.

##  Descripción de las variables

- **Edad**: entero (16–30), con algunos valores atípicos hasta 80.
- **Género**: categórica (Masculino, Femenino).
- **Lugar_Origen**: categórica (Urbano, Rural).
- **Promedio_Secundaria**: numérico (1.0–5.0).
- **Prueba_Admision**: numérico (0–100).
- **Nota_Primer_Semestre**: numérico (0.0–5.0, con valores atípicos 7–15).
- **Nivel_Socioeconomico**: categórica (Bajo, Medio, Alto).
- **Ayuda_Financiera**: categórica (Ninguna, Beca, Préstamo).
- **Desercion**: variable objetivo (Sí/No).

##  Valores nulos
Se introdujeron aleatoriamente en aproximadamente el 5% de las observaciones en todas las columnas.

##  Outliers
- **Edad**: se añadieron valores extremos (10, 50, 60, 70, 80).
- **Nota_Primer_Semestre**: se añadieron valores fuera del rango esperado (0, 7, 8, 10, 15).

## Uso
Este dataset puede ser utilizado para:
- Practicar limpieza de datos (manejo de nulos y outliers).
- Aplicar modelos de clasificación supervisada.
- Ejercicios de minería de datos y análisis predictivo.
