---
sidebar_position: 1
sidebar_label: Sobre el laboratorio
description: Presentación, objetivos, herramientas y estructura del laboratorio de Sistemas Operativos.
---

# Sistemas Operativos — Laboratorio

## Descripción

El componente de laboratorio acompaña las **16 semanas** del curso con **una sesión práctica semanal de 2 horas**. Su propósito es llevar a la práctica los conceptos teóricos de sistemas operativos mediante programación de sistemas en **lenguaje C** sobre un entorno **Linux / POSIX**, utilizando herramientas estándar de compilación, automatización, depuración y análisis de memoria.

:::info[Relación con la teoría]
Las sesiones de laboratorio refuerzan de forma aplicada el trabajo con llamadas al sistema de procesos (`fork`, `exec`, `wait`, `pipe`), gestión de memoria dinámica y depuración con Valgrind, programación multihilo con la API POSIX (`pthreads`) y mecanismos de sincronización (*mutexes*, variables de condición y semáforos).
:::

## Contenido resumido

El laboratorio se organiza en tres secciones dentro de la barra lateral:

1. **Prácticas:** enunciados de las prácticas evaluables por bloque temático (lenguaje C, procesos, hilos y E/S). Las fechas de entrega y sustentación se publican en la plataforma oficial del curso.
2. **Recursos:** referencias de apoyo en lenguaje C y arquitectura de sistemas.
3. **Tutoriales:** guías paso a paso sobre:
   - **Herramientas:** línea de comandos de Linux, compilación con `gcc`, automatización con `make`, depuración con `gdb` y detección de fugas/errores de memoria con `valgrind`.
   - **Procesos:** creación, jerarquía, espera y comunicación entre procesos.
   - **Hilos y sincronización:** API `pthreads`, exclusión mutua y semáforos.

## Recursos necesarios

### Entorno de trabajo

- Computador con un sistema operativo basado en **Linux** (instalación nativa, máquina virtual o **WSL 2** en Windows).

### Software y herramientas

1. **Git** — control de versiones y descarga de repositorios de prácticas.
2. **GCC** — compilador de C con soporte POSIX (`-Wall -Wextra -pthread`).
3. **Make** — automatización de compilación mediante `Makefile`.
4. **GDB** — depurador interactivo para inspeccionar pilas, variables y fallos de segmentación.
5. **Valgrind** — análisis dinámico de memoria y detección de fugas (`memcheck`).
6. **Python 3** *(opcional)* — requerido para ejecutar los simuladores de OSTEP y graficar experimentos de teoría.

## Interacción comunicativa

- Correo institucional del docente y monitores
- Plataforma virtual del curso (Moodle / Ude@)

## Docentes

- Danny Alexandro Múnera Ramírez
- Jheyson Argiro López Restrepo
- Ronal Davilmar Montoya Montoya
- Henry Alberto Arcila Ramírez
- Johnny Alexander Aguirre Morales
- Juan Felipe Gallo Rendón

## Bibliografía y referencias de apoyo

- Remzi H. Arpaci-Dusseau y Andrea C. Arpaci-Dusseau, ***Operating Systems: Three Easy Pieces*** (OSTEP) — [ostep.org](https://pages.cs.wisc.edu/~remzi/OSTEP/).
- Brian W. Kernighan y Dennis M. Ritchie, ***The C Programming Language***, 2.ª ed., Prentice Hall.
- Michael Kerrisk, ***The Linux Programming Interface***, No Starch Press.
- Suzanne J. Matthews, Tia Newhall y Kevin C. Webb, ***Dive into Systems*** — [diveintosystems.org](https://diveintosystems.org/).
- Páginas de manual de Linux (`man 2 fork`, `man 3 pthread_create`, `man 7 sem_overview`).
