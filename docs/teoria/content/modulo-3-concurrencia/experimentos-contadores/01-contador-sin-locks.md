---
title: "Experimento 1: Contador sin locks"
sidebar_position: 1
description: "Análisis experimental de condiciones de carrera y tiempos en un contador concurrente sin exclusión mutua (OSTEP, cap. 29)."
---

![Built with AI](https://img.shields.io/badge/Built%20with-AI-blue.svg)

:::caution[En revisión]
Este cuaderno experimental fue convertido automáticamente a partir del notebook original del curso y se encuentra en revisión editorial por parte del equipo docente.
:::

:::tip[Notebook interactivo y código fuente]
Este documento corresponde al análisis experimental del **Módulo 3 (Estructuras de datos basadas en locks — OSTEP, cap. 29)**.

- [Ver notebook original (`.ipynb`) en GitHub](https://github.com/udea-so/apuntes_2026-2_SO-virtual/blob/main/clase_16/ejemplos/counters/counter_without_locks/pruebas_contador_sin_locks.ipynb)
- [Abrir en Google Colab](https://colab.research.google.com/github/udea-so/apuntes_2026-2_SO-virtual/blob/main/clase_16/ejemplos/counters/counter_without_locks/pruebas_contador_sin_locks.ipynb)
- [Volver a las notas de Estructuras de datos basadas en locks](../03-estructuras-datos-locks.md)
:::

# Contador sin lock

Este notebook grafica los resultados del contador **sin ningún mecanismo de sincronización** que se presentaron en clase (diapositivas, p. 7): cada hilo incrementa un millón de veces el mismo contador compartido.

Los datos están escritos directamente en el notebook porque son los de la tabla de las diapositivas. Los valores que se obtienen al ejecutar `./counter_test` en otra máquina (o en otra ejecución) serán distintos: la race condition no es determinista.

```python
import matplotlib.pyplot as plt
import pandas as pd
```

```python
# Datos de la tabla de las diapositivas (p. 7)
data = {
    "Número de hilos": [1, 2, 4, 8, 16],
    "Valor esperado": [1_000_000, 2_000_000, 4_000_000, 8_000_000, 16_000_000],
    "Valor obtenido": [1_000_000, 1_030_174, 1_033_970, 1_309_698, 1_177_806],
    "Tiempo (s)": [0.004213, 0.004213, 0.025465, 0.044530, 0.088573],
}
df = pd.DataFrame(data)
df["Incrementos perdidos (%)"] = ((1 - df["Valor obtenido"] / df["Valor esperado"]) * 100).round(1)
df
```

<table className="dataframe">
  <thead>
    <tr>
      <th></th>
      <th>Número de hilos</th>
      <th>Valor esperado</th>
      <th>Valor obtenido</th>
      <th>Tiempo (s)</th>
      <th>Incrementos perdidos (%)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>1</td>
      <td>1000000</td>
      <td>1000000</td>
      <td>0.004213</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2</td>
      <td>2000000</td>
      <td>1030174</td>
      <td>0.004213</td>
      <td>48.5</td>
    </tr>
    <tr>
      <th>2</th>
      <td>4</td>
      <td>4000000</td>
      <td>1033970</td>
      <td>0.025465</td>
      <td>74.2</td>
    </tr>
    <tr>
      <th>3</th>
      <td>8</td>
      <td>8000000</td>
      <td>1309698</td>
      <td>0.044530</td>
      <td>83.6</td>
    </tr>
    <tr>
      <th>4</th>
      <td>16</td>
      <td>16000000</td>
      <td>1177806</td>
      <td>0.088573</td>
      <td>92.6</td>
    </tr>
  </tbody>
</table>

## 1. Valor esperado vs. valor obtenido

Con un solo hilo el resultado es correcto. Con dos o más, el valor obtenido queda muy por debajo del esperado: los incrementos que se pierden son los que se sobrescriben cuando dos hilos leen el mismo valor de `value` antes de que alguno escriba el resultado (race condition).

```python
plt.figure(figsize=(8, 5))
plt.plot(df["Número de hilos"], df["Valor esperado"], marker="o", label="Valor esperado")
plt.plot(df["Número de hilos"], df["Valor obtenido"], marker="s", label="Valor obtenido")
plt.title("Contador sin lock: valor esperado vs. obtenido")
plt.xlabel("Número de hilos")
plt.ylabel("Valor del contador")
plt.xticks(df["Número de hilos"])
plt.legend()
plt.grid(True)
plt.show()
```

    
![png](./01-contador-sin-locks_files/output_4_0.png)
    

## 2. Porcentaje de incrementos perdidos

```python
plt.figure(figsize=(8, 5))
plt.bar(df["Número de hilos"].astype(str), df["Incrementos perdidos (%)"], color="tomato")
plt.title("Incrementos perdidos respecto al valor esperado")
plt.xlabel("Número de hilos")
plt.ylabel("Incrementos perdidos (%)")
plt.grid(axis="y")
plt.show()
```

    
![png](./01-contador-sin-locks_files/output_6_0.png)
    

## 3. Tiempo de ejecución

```python
plt.figure(figsize=(8, 5))
plt.plot(df["Número de hilos"], df["Tiempo (s)"], marker="o", linewidth=2)
plt.title("Contador sin lock: tiempo de ejecución")
plt.xlabel("Número de hilos")
plt.ylabel("Tiempo (s)")
plt.xticks(df["Número de hilos"])
plt.grid(True)
plt.show()
```

    
![png](./01-contador-sin-locks_files/output_8_0.png)
    

## Conclusiones

- `c->value++` no es una operación atómica: se compila como leer, sumar y escribir, y dos hilos pueden intercalarse entre esos pasos.
- Con más de un hilo se pierde la mayor parte de los incrementos, y la cantidad perdida cambia de una ejecución a otra.
- El programa es rápido porque no hay sincronización, pero el resultado es incorrecto. El siguiente paso es el contador preciso (`../precise_counter/`), que protege la región crítica con un lock.

---

:::info[Nota de transparencia]
Página generada automáticamente con `scripts/import_notebooks.py` a partir de los cuadernos experimentales del curso, bajo supervisión docente. Si identifica alguna inconsistencia en los datos o gráficas, por favor infórmela al docente o abra un *issue* en el repositorio.
:::
