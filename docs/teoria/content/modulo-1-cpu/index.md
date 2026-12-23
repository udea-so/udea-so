---
title: "Módulo 1: Virtualización de CPU"
sidebar_position: 0
description: Resumen, ruta de estudio y recursos del Módulo 1 (Virtualización de CPU) — Semanas 1 a 4.
---

# Módulo 1: Virtualización de CPU

**Semanas de referencia:** Semanas 1 a 4 · **Texto guía:** *Operating Systems: Three Easy Pieces* (OSTEP), Parte I (caps. 1–8 y 11).

En este módulo se estudia cómo el sistema operativo crea la ilusión de que cada programa dispone de su propia CPU mediante la abstracción de **proceso**, el mecanismo de **ejecución directa limitada (LDE)** y las **políticas de planificación** hasta llegar a un planificador de propósito general (**MLFQ**).

## Ruta de estudio del módulo

| Semana | Tema | Notas de clase | Diapositivas | Texto guía (OSTEP) | Videos | Práctica / Simulador |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Introducción al curso y a los SO | [Introducción a los SO](./01-introduccion-so.md) | [Presentación](https://docs.google.com/presentation/d/1kLoy5we2knl6xbim4TNmQRf9-VvWtJ15lIVC-udkh_Y/edit?usp=sharing) · [Intro SO](https://docs.google.com/presentation/d/1IV6ztPZJ9aXnPsRz8WEXBekOROn-HkjQfxCGe5hT6IU/edit#slide=id.p) | [Cap. 1](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-threeeasy.pdf) · [Cap. 2](https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf) | [Intro curso](https://www.youtube.com/playlist?list=PLlTZ99qnw3zKBiKz7pZ_ErH3AR3rpaaKT) · [Intro SO](https://www.youtube.com/playlist?list=PLlTZ99qnw3zJRn69WubeN6zhBNlVHlVzx) | [Código `cpu/mem/threads/io`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_02/apuntes/code) |
| 2 | Procesos | [Procesos](./02-procesos.md) | [Procesos](https://docs.google.com/presentation/d/1oBfm0YRBtAb2uA35_tqKNgxe0paanBROlxZdNb_Sn7E/edit#slide=id.g30f4af64ab_1_24) | [Cap. 3](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-virtualization.pdf) · [Cap. 4](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf) · [Cap. 5](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf) | [Lista Procesos](https://www.youtube.com/playlist?list=PLlTZ99qnw3zK0T4115PylykVzQGlmu7tT) | [`process-run.py`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_03/simulacion) |
| 2 | Ejecución Directa Limitada (LDE) | [Ejecución Directa Limitada](./03-ejecucion-directa-limitada.md) | [LDE](https://docs.google.com/presentation/d/1bvkjG8gSf6a__g3VydIy0tHeDFyOXzw68CRit1vk3b8/edit#slide=id.g30f4af64ab_1_24) | [Cap. 6](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf) | [Lista LDE](https://www.youtube.com/playlist?list=PLlTZ99qnw3zJI_gchXlzOenG6uBDqa0Je) | — |
| 3 | Políticas de planificación (FCFS, SJF, STCF, RR) | [Planificación de CPU](./04-planificacion-cpu.md) | [Planificación](https://docs.google.com/presentation/d/1uL11eSn2rEc9Y5yZvz6dIBQHeGpuxdcsS61d9YKQCuY/edit#slide=id.p) | [Cap. 7](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf) | [Lista Planificación](https://www.youtube.com/playlist?list=PLlTZ99qnw3zIU86Ev83CTucnZId9LpQLi) | [`scheduler.py`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_05/simulador) |
| 3 | Multi-Level Feedback Queue (MLFQ) | [Planificador MLFQ](./05-mlfq.md) | [MLFQ](https://docs.google.com/presentation/d/1xJOgDViMgrKHM_Di7lBo1DtukPzWh9CAAWxpbm-iAQk/edit#slide=id.p) | [Cap. 8](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-mlfq.pdf) · [Cap. 11](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-dialogue.pdf) | [Lista MLFQ](https://www.youtube.com/playlist?list=PLlTZ99qnw3zKMsdok4wLn_e-zj8PPU-fp) | [`mlfq.py`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_06/simulador) |
| 4 | Taller integrador de planificación | [Taller de planificación](./06-taller-planificacion.md) | — | Caps. 7 y 8 | — | [Taller Módulo 1](./06-taller-planificacion.md) |

## Bibliografía complementaria del módulo

- **Tanenbaum & Bos**, *Modern Operating Systems* (4.ª ed.), caps. 1–2 (definición de SO, procesos, planificación).
- **Silberschatz, Galvin & Gagne**, *Operating System Concepts* (10.ª ed.), caps. 1–5 (estructura de SO, procesos, planificación de CPU).
- **Intel® 64 and IA-32 Architectures Software Developer's Manual**, Vol. 3A, §§3.4.2 y 5.5 (niveles de privilegio CPL y transiciones de modo).
- **xv6** (*A simple, Unix-like teaching operating system*, MIT PDOS): `struct proc` y `struct context`.
