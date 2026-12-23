---
title: "Experimento 2: Contador preciso (con mutex)"
sidebar_position: 2
description: "Análisis experimental de escalabilidad y tiempos de un contador protegido por un único mutex POSIX (OSTEP, cap. 29)."
---

![Built with AI](https://img.shields.io/badge/Built%20with-AI-blue.svg)

:::caution[En revisión]
Este cuaderno experimental fue convertido automáticamente a partir del notebook original del curso y se encuentra en revisión editorial por parte del equipo docente.
:::

:::tip[Notebook interactivo y código fuente]
Este documento corresponde al análisis experimental del **Módulo 3 (Estructuras de datos basadas en locks — OSTEP, cap. 29)**.

- [Ver notebook original (`.ipynb`) en GitHub](https://github.com/udea-so/apuntes_2026-2_SO-virtual/blob/main/clase_16/ejemplos/counters/precise_counter/pruebas_contador_preciso.ipynb)
- [Abrir en Google Colab](https://colab.research.google.com/github/udea-so/apuntes_2026-2_SO-virtual/blob/main/clase_16/ejemplos/counters/precise_counter/pruebas_contador_preciso.ipynb)
- [Volver a las notas de Estructuras de datos basadas en locks](../03-estructuras-datos-locks.md)
:::

# Contador preciso (con un único lock)

Este notebook lee `results_lock.csv`, generado por `./benchmark_precise_counter`, y grafica el tiempo en función del número de hilos. Cada hilo incrementa un millón de veces el mismo contador, protegido por un `pthread_mutex_t`.

> **Importante:** el notebook debe ejecutarse desde esta carpeta, donde está `results_lock.csv`.

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results_lock.csv")
# Speedup ideal = 1: con N hilos se hace N veces más trabajo en el mismo tiempo
df["T(N) / T(1)"] = (df["Time(s)"] / df["Time(s)"].iloc[0]).round(1)
df
```

<table className="dataframe">
  <thead>
    <tr>
      <th></th>
      <th>Threads</th>
      <th>Time(s)</th>
      <th>Expected</th>
      <th>Actual</th>
      <th>T(N) / T(1)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>1</td>
      <td>0.0346</td>
      <td>1000000</td>
      <td>1000000</td>
      <td>1.0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2</td>
      <td>0.1373</td>
      <td>2000000</td>
      <td>2000000</td>
      <td>4.0</td>
    </tr>
    <tr>
      <th>2</th>
      <td>4</td>
      <td>0.2839</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>8.2</td>
    </tr>
    <tr>
      <th>3</th>
      <td>8</td>
      <td>0.6336</td>
      <td>8000000</td>
      <td>8000000</td>
      <td>18.3</td>
    </tr>
    <tr>
      <th>4</th>
      <td>16</td>
      <td>1.3247</td>
      <td>16000000</td>
      <td>16000000</td>
      <td>38.3</td>
    </tr>
  </tbody>
</table>

```python
plt.figure(figsize=(8, 5))
plt.plot(df["Threads"], df["Time(s)"], marker="o", label="Contador preciso")
plt.axhline(df["Time(s)"].iloc[0], color="gray", linestyle="--", label="Escalamiento perfecto")
plt.xlabel("Número de hilos")
plt.ylabel("Tiempo (s)")
plt.title("Contador preciso: tiempo vs. número de hilos")
plt.xticks(df["Threads"])
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
```

    
![png](./02-contador-preciso_files/output_2_0.png)
    

## Observaciones

- El valor obtenido (`Actual`) coincide con el esperado en todas las filas: el mutex elimina la race condition.
- Con N hilos se hace N veces más trabajo. Si los hilos trabajaran en paralelo, el tiempo se mantendría cerca de la línea gris (escalamiento perfecto, diapositivas p. 13). En cambio, el tiempo crece con el número de hilos: el lock obliga a que los incrementos se hagan de a uno, y además los hilos compiten por adquirirlo.
- La columna `T(N) / T(1)` muestra cuántas veces más tarda el programa con N hilos que con uno.

## Conclusión

El lock garantiza la corrección, pero el contador **escala pobremente** (diapositivas p. 12). Esa es la motivación del contador aproximado (`../sloppy_counter/`).

---

:::info[Nota de transparencia]
Página generada automáticamente con `scripts/import_notebooks.py` a partir de los cuadernos experimentales del curso, bajo supervisión docente. Si identifica alguna inconsistencia en los datos o gráficas, por favor infórmela al docente o abra un *issue* en el repositorio.
:::
