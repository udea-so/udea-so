---
title: "Experimento 3: Contador aproximado (sloppy counter)"
sidebar_position: 3
description: "Análisis experimental del contador aproximado variando número de hilos y umbral S (OSTEP, cap. 29)."
---

![Built with AI](https://img.shields.io/badge/Built%20with-AI-blue.svg)

:::caution[En revisión]
Este cuaderno experimental fue convertido automáticamente a partir del notebook original del curso y se encuentra en revisión editorial por parte del equipo docente.
:::

:::tip[Notebook interactivo y código fuente]
Este documento corresponde al análisis experimental del **Módulo 3 (Estructuras de datos basadas en locks — OSTEP, cap. 29)**.

- [Ver notebook original (`.ipynb`) en GitHub](https://github.com/udea-so/apuntes_2026-2_SO-virtual/blob/main/clase_16/ejemplos/counters/sloppy_counter/pruebas_contador_aproximado.ipynb)
- [Abrir en Google Colab](https://colab.research.google.com/github/udea-so/apuntes_2026-2_SO-virtual/blob/main/clase_16/ejemplos/counters/sloppy_counter/pruebas_contador_aproximado.ipynb)
- [Volver a las notas de Estructuras de datos basadas en locks](../03-estructuras-datos-locks.md)
:::

# Contador aproximado (sloppy counter), versión de las diapositivas

Este notebook grafica los resultados de los dos benchmarks de esta carpeta:

- `results_sloppy.csv` (`./benchmark_sloppy`): 1, 2, 4, 8 y 16 hilos, un millón de incrementos por hilo, umbral S = 1024 (diapositivas p. 24).
- `results_thresh_amt1.csv` (`./benchmark_thresh`): 4 hilos, un millón de incrementos por hilo, S de 1 a 1024 (diapositivas p. 25).

Para comparar, también lee `../precise_counter/results_lock.csv`, obtenido con los mismos parámetros.

> **Importante:** el notebook debe ejecutarse desde esta carpeta.

```python
import pandas as pd
import matplotlib.pyplot as plt

sloppy = pd.read_csv("results_sloppy.csv")
thresh = pd.read_csv("results_thresh_amt1.csv")
precise = pd.read_csv("../precise_counter/results_lock.csv")
```

## 1. El valor es aproximado

`get()` solo lee `global`. Lo que quedó en los contadores locales sin llegar al umbral no se transfiere y no aparece en el resultado. Ese residuo no es aleatorio: con `amt = 1`, cada contador local transfiere exactamente cada S incrementos, así que al final le quedan (incrementos que recibió) mod S.

```python
sloppy["Diferencia"] = sloppy["Expected"] - sloppy["Actual"]
sloppy
```

<table className="dataframe">
  <thead>
    <tr>
      <th></th>
      <th>Threads</th>
      <th>Time(s)</th>
      <th>Expected</th>
      <th>Actual</th>
      <th>Diferencia</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>1</td>
      <td>0.0406</td>
      <td>1000000</td>
      <td>999424</td>
      <td>576</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2</td>
      <td>0.1524</td>
      <td>2000000</td>
      <td>1998848</td>
      <td>1152</td>
    </tr>
    <tr>
      <th>2</th>
      <td>4</td>
      <td>0.2620</td>
      <td>4000000</td>
      <td>3997696</td>
      <td>2304</td>
    </tr>
    <tr>
      <th>3</th>
      <td>8</td>
      <td>0.4399</td>
      <td>8000000</td>
      <td>7995392</td>
      <td>4608</td>
    </tr>
    <tr>
      <th>4</th>
      <td>16</td>
      <td>0.9105</td>
      <td>16000000</td>
      <td>15998976</td>
      <td>1024</td>
    </tr>
  </tbody>
</table>

## 2. Tiempo vs. número de hilos (comparado con el contador preciso)

```python
plt.figure(figsize=(8, 5))
plt.plot(precise["Threads"], precise["Time(s)"], marker="x", label="Preciso (un lock)")
plt.plot(sloppy["Threads"], sloppy["Time(s)"], marker="o", label="Aproximado, S = 1024 (diapositivas)")
plt.xlabel("Número de hilos")
plt.ylabel("Tiempo (s)")
plt.title("Preciso vs. aproximado (versión de las diapositivas)")
plt.xticks(sloppy["Threads"])
plt.grid(True)
plt.legend()
plt.show()
```

    
![png](./03-contador-aproximado_files/output_5_0.png)
    

## 3. Tiempo vs. umbral S (4 hilos)

```python
thresh["Diferencia"] = thresh["Expected"] - thresh["Actual"]
display(thresh)

plt.figure(figsize=(8, 5))
plt.plot(thresh["Threshold"], thresh["Time(s)"], marker="x")
plt.xscale("log", base=2)
plt.xticks(thresh["Threshold"], thresh["Threshold"])
plt.xlabel("Umbral S (sloppiness)")
plt.ylabel("Tiempo (s)")
plt.title("Contador aproximado (diapositivas): tiempo vs. S, 4 hilos")
plt.grid(True)
plt.show()
```

<table className="dataframe">
  <thead>
    <tr>
      <th></th>
      <th>Threshold</th>
      <th>Time(s)</th>
      <th>Expected</th>
      <th>Actual</th>
      <th>Diferencia</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>1</td>
      <td>0.5499</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2</td>
      <td>0.3659</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>2</th>
      <td>4</td>
      <td>0.3296</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>3</th>
      <td>8</td>
      <td>0.3303</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>4</th>
      <td>16</td>
      <td>0.3179</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>5</th>
      <td>32</td>
      <td>0.3736</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>6</th>
      <td>64</td>
      <td>0.3167</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>7</th>
      <td>128</td>
      <td>0.3059</td>
      <td>4000000</td>
      <td>3999744</td>
      <td>256</td>
    </tr>
    <tr>
      <th>8</th>
      <td>256</td>
      <td>0.3099</td>
      <td>4000000</td>
      <td>3999744</td>
      <td>256</td>
    </tr>
    <tr>
      <th>9</th>
      <td>512</td>
      <td>0.2987</td>
      <td>4000000</td>
      <td>3999744</td>
      <td>256</td>
    </tr>
    <tr>
      <th>10</th>
      <td>1024</td>
      <td>0.3001</td>
      <td>4000000</td>
      <td>3997696</td>
      <td>2304</td>
    </tr>
  </tbody>
</table>

    
![png](./03-contador-aproximado_files/output_7_1.png)
    

## Observaciones

- **Exactitud.** Con S = 1 el valor es exacto. A medida que S crece, el residuo puede crecer (hasta S − 1 por contador local), y el valor global se retrasa respecto al real (diapositivas p. 25).
- **Desempeño.** En la máquina de referencia, con pocos hilos esta versión es incluso un poco más lenta que el contador preciso (cada incremento toma un lock local además de, a veces, el global), y con muchos hilos es solo algo más rápida. En el barrido de S, a partir de S = 4 el tiempo casi no baja. Esto **no** se parece a las gráficas de OSTEP de las diapositivas (p. 24 y 25), donde el contador aproximado es casi plano y el tiempo cae con S.

La causa no está en la lógica del contador sino en cómo quedan sus datos en memoria: los 8 contadores locales (`int local[NUMCPUS]`) caben en una sola línea de caché, así que los hilos que actualizan contadores distintos se invalidan esa línea entre sí en cada incremento (*false sharing*). La carpeta `../comparison/` repite los dos experimentos con cada contador local en su propia línea de caché.

---

:::info[Nota de transparencia]
Página generada automáticamente con `scripts/import_notebooks.py` a partir de los cuadernos experimentales del curso, bajo supervisión docente. Si identifica alguna inconsistencia en los datos o gráficas, por favor infórmela al docente o abra un *issue* en el repositorio.
:::
