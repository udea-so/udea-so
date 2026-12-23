---
title: "Módulo 2: Virtualización de Memoria"
sidebar_position: 0
description: Resumen, ruta de estudio y recursos del Módulo 2 (Virtualización de Memoria) — Semanas 5 a 8.
---

# Módulo 2: Virtualización de Memoria

**Semanas de referencia:** Semanas 5 a 8 · **Texto guía:** *Operating Systems: Three Easy Pieces* (OSTEP), Parte I (caps. 12–24).

En este módulo se aborda cómo el sistema operativo ofrece a cada proceso la ilusión de un espacio de direcciones privado, grande y seguro sobre una única memoria física compartida, recorriendo la evolución desde **base & bounds** y **segmentación** hasta **paginación**, **TLB**, **tablas de páginas multinivel** y **swapping** (mecanismos y políticas de reemplazo).

:::info[Cobertura actual de notas de clase]
Siete de los ocho temas del módulo cuentan con notas de clase completas. El tema **Tablas de páginas multinivel (OSTEP, cap. 20)** está marcado como **pendiente de notas de clase**, pero dispone de sus diapositivas, lista de reproducción en YouTube y lectura del texto guía.
:::

## Ruta de estudio del módulo

| Semana | Tema | Notas de clase | Diapositivas | Texto guía (OSTEP) | Videos | Práctica / Simulador |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 5 | Memoria virtual y espacio de direcciones | [Espacio de direcciones](./01-memoria-virtual-espacio-direcciones.md) | [Memoria Virtual](https://docs.google.com/presentation/d/1uhDHNZR-u_hju__2FHazJELPvLidWcbjMUGVV9HM1_8/edit#slide=id.p) | [Cap. 12](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-vm.pdf) · [Cap. 13](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf) | [Lista Memoria Virtual](https://www.youtube.com/playlist?list=PLlTZ99qnw3zI156DnFfGHG8ye4dWE1UyJ) | [Lab `address_spaces`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_07/apuntes/address_spaces/lab) |
| 5 | Traducción de direcciones (Base & Bound) | [Base & Bound](./02-traduccion-base-bound.md) | [Memoria Virtual](https://docs.google.com/presentation/d/1uhDHNZR-u_hju__2FHazJELPvLidWcbjMUGVV9HM1_8/edit#slide=id.p) | [Cap. 15](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-mechanism.pdf) | [Lista Memoria Virtual](https://www.youtube.com/playlist?list=PLlTZ99qnw3zI156DnFfGHG8ye4dWE1UyJ) | [`relocation.py`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_08/simulador) |
| 6 | Segmentación | [Segmentación](./03-segmentacion.md) | [Segmentación](https://docs.google.com/presentation/d/16HWUm0kzzZTWwk79vyB0QK-r_gaphZ9f0F6zr3kQ4uU/edit#slide=id.p) | [Cap. 16](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-segmentation.pdf) | [Lista Segm. y Paginación](https://www.youtube.com/playlist?list=PLlTZ99qnw3zI8upvQZoUc4vuQcT5cVd0I) | [`segmentation.py`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_09/simulador) |
| 6 | Paginación (introducción) | [Paginación](./04-paginacion.md) | [Paginación](https://docs.google.com/presentation/d/1AgfPiaS3_0zWWmsKwIhTYIfkx1cGprNlmjM3qre38vA/edit#slide=id.p) | [Cap. 18](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf) | [Lista Segm. y Paginación](https://www.youtube.com/playlist?list=PLlTZ99qnw3zI8upvQZoUc4vuQcT5cVd0I) | [`paging-linear-translate.py`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_10/simulador) |
| 7 | Acelerando la traducción: TLB | [TLB](./05-tlb.md) | [TLB y Tablas](https://docs.google.com/presentation/d/1mz9gO35sxazxodTrpplOFdi2vmJ-FalTzfDyMeNdn1Y/edit#slide=id.p) | [Cap. 19](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf) | [Lista TLB](https://www.youtube.com/playlist?list=PLlTZ99qnw3zI2XxQqse_JM0NY2VSdxLP9) | [Práctica `tlb_bench`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_11/simulacion) |
| 7 | Reduciendo el tamaño de las tablas (Multinivel) | [Tablas multinivel *(pendiente)*](./06-tablas-paginas-multinivel.md) | [TLB y Tablas](https://docs.google.com/presentation/d/1mz9gO35sxazxodTrpplOFdi2vmJ-FalTzfDyMeNdn1Y/edit#slide=id.p) | [Cap. 20](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf) | [Lista Tablas Multinivel](https://www.youtube.com/playlist?list=PLlTZ99qnw3zL4G_QZH9vVb_3UzZyoQZDU) | — |
| 8 | Más allá de la memoria física: mecanismos | [Swapping: mecanismos](./07-swapping-mecanismos.md) | [Swap: Mecanismos](https://docs.google.com/presentation/d/1GNxZJYs9wEDjA0gRdkH5GI07cd4_kPweQho4BJ9-YIc/edit#slide=id.p) | [Cap. 21](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys.pdf) | [Lista Swap Mecanismos](https://www.youtube.com/playlist?list=PLlTZ99qnw3zLKxI5vy8JuSZRHn9pR8G8P) | [`mem.c` + `vmstat`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_12/simulador) |
| 8 | Más allá de la memoria física: políticas | [Swapping: políticas](./08-swapping-politicas.md) | [Swap: Políticas](https://docs.google.com/presentation/d/1I2GsKHMHNeamGptOyIzIbTSgC7n6M8DYK0uhzIEbLuE/edit#slide=id.p) | [Cap. 22](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf) · [Cap. 24](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-dialogue.pdf) | [Lista Swap Políticas](https://www.youtube.com/playlist?list=PLlTZ99qnw3zLTv0gby0YT3_F1JuRjBM_x) | [`paging-policy.py`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_13/simulador) |

## Bibliografía complementaria del módulo

- **Silberschatz, Galvin & Gagne**, *Operating System Concepts* (10.ª ed.), caps. 9–10 (memoria principal, segmentación, paginación y memoria virtual).
- **Bryant & O'Hallaron**, *Computer Systems: A Programmer's Perspective* (CS:APP, 3.ª ed.), cap. 9 (memoria virtual y hardware de traducción).
- **Notas ECE 3600** sobre OSTEP caps. 21 y 22 ([fog.misty.com](https://fog.misty.com/perry/os/)).
