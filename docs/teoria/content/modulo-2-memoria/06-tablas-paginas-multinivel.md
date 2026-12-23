---
title: "Reduciendo el tamaño de las tablas: Paginación multinivel"
sidebar_position: 6
description: Material de estudio sobre tablas de páginas más pequeñas (páginas más grandes, enfoque híbrido paginación + segmentación y tablas de páginas multinivel) — OSTEP, cap. 20.
---

# Reduciendo el tamaño de las tablas: Paginación multinivel

**Módulo 2 · Semana 7** · **Texto guía:** OSTEP, cap. 20 (*Paging: Smaller Tables*).

:::info[Notas de clase pendientes]
Este tema forma parte del programa del Módulo 2, pero actualmente **no cuenta con notas de clase complementarias** derivadas de sesión. Mientras se elaboran, utilice el material oficial del curso (videos, diapositivas y lectura del capítulo 20 de OSTEP) listado a continuación.
:::

## Pregunta guía (OSTEP, cap. 20)

En [Paginación](./04-paginacion.md) se observó que una tabla de páginas lineal para un espacio de direcciones de 32 bits con páginas de 4 KB y PTEs de 4 bytes ocupa **4 MB por proceso** (400 MB con 100 procesos), incluso cuando la mayoría del espacio virtual está sin usar. ¿Cómo reducir el tamaño en memoria de las tablas de páginas sin sacrificar la flexibilidad de la paginación?

En este tema se estudian tres alternativas principales:

1. **Páginas más grandes** (y su contrapartida: fragmentación interna).
2. **Enfoque híbrido:** combinación de paginación y segmentación (una tabla de páginas por segmento con registros base/límite para cada tabla).
3. **Tablas de páginas multinivel (*multi-level page tables*):** transformar la tabla lineal en un árbol encabezado por un *page directory*, asignando páginas de tabla solo para regiones efectivamente válidas del espacio de direcciones (a costa de accesos adicionales a memoria en un *TLB miss*).

## Videos de clase

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?list=PLlTZ99qnw3zL4G_QZH9vVb_3UzZyoQZDU" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

## Material de apoyo

- **Diapositivas:** [TLB y Tablas de páginas multinivel (Google Slides)](https://docs.google.com/presentation/d/1mz9gO35sxazxodTrpplOFdi2vmJ-FalTzfDyMeNdn1Y/edit#slide=id.p)
- **Texto guía (OSTEP):** [Capítulo 20 — *Paging: Smaller Tables* (PDF)](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf)
- **Simulador de OSTEP:** [`paging-multilevel-translate.py` (ostep-homework)](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/vm-smalltables)

<details>
  <summary><strong>Ver presentación embebida</strong></summary>

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vRuSNw8PZ4GNU7bdfE0IJ6T4AOlZn-i1SBs7_POjZ8yNttfN95rZVuSLCxfwp9gnbg-2RgRiWxVtIuK/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

</details>

## Referencias complementarias

- **Silberschatz, Galvin & Gagne**, *Operating System Concepts* (10.ª ed.), §9.5 (*Structure of the Page Table*: paginación jerárquica, tablas hash e invertidas).
- **Bryant & O'Hallaron**, *Computer Systems: A Programmer's Perspective* (3.ª ed.), §9.6.3 (*Multi-Level Page Tables*).
