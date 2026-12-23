---
title: "Experimento 4: Comparación de contadores y false sharing"
sidebar_position: 4
description: "Comparación experimental entre contador preciso y aproximado con y sin alineación de caché para evitar false sharing (OSTEP, cap. 29)."
---

![Built with AI](https://img.shields.io/badge/Built%20with-AI-blue.svg)

:::caution[En revisión]
Este cuaderno experimental fue convertido automáticamente a partir del notebook original del curso y se encuentra en revisión editorial por parte del equipo docente.
:::

:::tip[Notebook interactivo y código fuente]
Este documento corresponde al análisis experimental del **Módulo 3 (Estructuras de datos basadas en locks — OSTEP, cap. 29)**.

- [Ver notebook original (`.ipynb`) en GitHub](https://github.com/udea-so/apuntes_2026-2_SO-virtual/blob/main/clase_16/ejemplos/counters/comparison/comparacion_contadores.ipynb)
- [Abrir en Google Colab](https://colab.research.google.com/github/udea-so/apuntes_2026-2_SO-virtual/blob/main/clase_16/ejemplos/counters/comparison/comparacion_contadores.ipynb)
- [Volver a las notas de Estructuras de datos basadas en locks](../03-estructuras-datos-locks.md)
:::

# Contador preciso vs. contador aproximado sin false sharing

Este notebook grafica los resultados de `./run_benchmark` y los compara con los de la versión del contador aproximado de las diapositivas (`../sloppy_counter/`), obtenidos con los mismos parámetros:

| Archivo | Experimento |
|---|---|
| `results.csv` | Preciso y aproximado sin false sharing (S = 1024) con 1, 2, 4, 8 y 16 hilos, un millón de incrementos por hilo |
| `results_threshold.csv` | Aproximado sin false sharing, 4 hilos, S de 1 a 1024 |
| `../sloppy_counter/results_sloppy.csv` | Aproximado de las diapositivas, mismos parámetros que `results.csv` |
| `../sloppy_counter/results_thresh_amt1.csv` | Aproximado de las diapositivas, mismos parámetros que `results_threshold.csv` |

Las dos versiones del contador aproximado tienen la misma lógica (`update()` es idéntica). La única diferencia es que aquí cada contador local y su lock ocupan su propia línea de caché de 64 bytes.

> **Importante:** el notebook debe ejecutarse desde esta carpeta.

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results.csv")
precise = df[df["CounterType"] == "Precise"]
approx = df[df["CounterType"] == "Approximate"]
slides = pd.read_csv("../sloppy_counter/results_sloppy.csv")

thresh = pd.read_csv("results_threshold.csv")
thresh_slides = pd.read_csv("../sloppy_counter/results_thresh_amt1.csv")
```

## 1. Tiempo vs. número de hilos (OSTEP, Fig. 29.5; diapositivas p. 12 y 24)

```python
plt.figure(figsize=(9, 5.5))
plt.plot(precise["Threads"], precise["Time(s)"], "x-", color="C0", label="Preciso (un lock)")
plt.plot(slides["Threads"], slides["Time(s)"], "s--", color="C1", label="Aproximado, versión de las diapositivas")
plt.plot(approx["Threads"], approx["Time(s)"], "o-", color="C2", label="Aproximado sin false sharing")
plt.xlabel("Número de hilos")
plt.ylabel("Tiempo (s)")
plt.title("Preciso vs. aproximado (S = 1024, un millón de incrementos por hilo)")
plt.xticks(precise["Threads"])
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()

tabla = pd.DataFrame({
    "Preciso (s)": precise.set_index("Threads")["Time(s)"],
    "Aproximado, diapositivas (s)": slides.set_index("Threads")["Time(s)"],
    "Aproximado sin false sharing (s)": approx.set_index("Threads")["Time(s)"],
})
tabla["Preciso / sin false sharing"] = (tabla["Preciso (s)"] / tabla["Aproximado sin false sharing (s)"]).round(1)
tabla
```

    
![png](./04-comparacion-contadores_files/output_3_0.png)
    

<table className="dataframe">
  <thead>
    <tr>
      <th></th>
      <th>Preciso (s)</th>
      <th>Aproximado, diapositivas (s)</th>
      <th>Aproximado sin false sharing (s)</th>
      <th>Preciso / sin false sharing</th>
    </tr>
    <tr>
      <th>Threads</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1</th>
      <td>0.0334</td>
      <td>0.0406</td>
      <td>0.0400</td>
      <td>0.8</td>
    </tr>
    <tr>
      <th>2</th>
      <td>0.1342</td>
      <td>0.1524</td>
      <td>0.0409</td>
      <td>3.3</td>
    </tr>
    <tr>
      <th>4</th>
      <td>0.2760</td>
      <td>0.2620</td>
      <td>0.0417</td>
      <td>6.6</td>
    </tr>
    <tr>
      <th>8</th>
      <td>0.6339</td>
      <td>0.4399</td>
      <td>0.0569</td>
      <td>11.1</td>
    </tr>
    <tr>
      <th>16</th>
      <td>1.2932</td>
      <td>0.9105</td>
      <td>0.1510</td>
      <td>8.6</td>
    </tr>
  </tbody>
</table>

## 2. Tiempo vs. umbral S, 4 hilos (OSTEP, Fig. 29.6; diapositivas p. 25)

```python
plt.figure(figsize=(9, 5.5))
plt.plot(thresh_slides["Threshold"], thresh_slides["Time(s)"], "s--", color="C1", label="Aproximado, versión de las diapositivas")
plt.plot(thresh["Threshold"], thresh["Time(s)"], "o-", color="C2", label="Aproximado sin false sharing")
plt.xscale("log", base=2)
plt.xticks(thresh["Threshold"], thresh["Threshold"])
plt.xlabel("Umbral S (sloppiness)")
plt.ylabel("Tiempo (s)")
plt.title("Contador aproximado: tiempo vs. S (4 hilos)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()

thresh.assign(Diferencia=thresh["Expected"] - thresh["Actual"])
```

    
![png](./04-comparacion-contadores_files/output_5_0.png)
    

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
      <td>0.5714</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2</td>
      <td>0.3238</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>2</th>
      <td>4</td>
      <td>0.2276</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>3</th>
      <td>8</td>
      <td>0.1602</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>4</th>
      <td>16</td>
      <td>0.1186</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>5</th>
      <td>32</td>
      <td>0.0773</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>6</th>
      <td>64</td>
      <td>0.0583</td>
      <td>4000000</td>
      <td>4000000</td>
      <td>0</td>
    </tr>
    <tr>
      <th>7</th>
      <td>128</td>
      <td>0.0529</td>
      <td>4000000</td>
      <td>3999744</td>
      <td>256</td>
    </tr>
    <tr>
      <th>8</th>
      <td>256</td>
      <td>0.0536</td>
      <td>4000000</td>
      <td>3999744</td>
      <td>256</td>
    </tr>
    <tr>
      <th>9</th>
      <td>512</td>
      <td>0.0440</td>
      <td>4000000</td>
      <td>3999744</td>
      <td>256</td>
    </tr>
    <tr>
      <th>10</th>
      <td>1024</td>
      <td>0.0464</td>
      <td>4000000</td>
      <td>3997696</td>
      <td>2304</td>
    </tr>
  </tbody>
</table>

## Conclusiones

1. **Contador preciso.** El tiempo crece con el número de hilos: el único lock serializa los incrementos y escala pobremente.
2. **Contador aproximado sin false sharing.** Con hasta 4 hilos (los núcleos físicos de la máquina de referencia) el tiempo es casi el mismo aunque el trabajo total se multiplique, como en la gráfica de OSTEP. Con 8 y 16 hilos el tiempo sube un poco: 8 hilos comparten 4 núcleos físicos (*hyperthreading*) y con 16 hay dos hilos por contador local.
3. **El umbral S.** Con S pequeño el contador es lento (con S = 1 cada incremento toma también el lock global) y su valor es exacto; con S grande es rápido pero `get()` se retrasa respecto al valor real.
4. **La distribución en memoria importa.** La versión de las diapositivas tiene la misma lógica, pero sus contadores locales comparten una línea de caché y por eso casi no mejora frente al contador preciso. Para que una estructura con locks por CPU escale, los datos que cada hilo modifica deben estar en líneas de caché distintas.

---

:::info[Nota de transparencia]
Página generada automáticamente con `scripts/import_notebooks.py` a partir de los cuadernos experimentales del curso, bajo supervisión docente. Si identifica alguna inconsistencia en los datos o gráficas, por favor infórmela al docente o abra un *issue* en el repositorio.
:::
