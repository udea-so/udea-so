---
title: "Módulo 3: Concurrencia"
sidebar_position: 0
description: Resumen, ruta de estudio y recursos del Módulo 3 (Concurrencia) — Semanas 9 a 12.
---

# Módulo 3: Concurrencia

**Semanas de referencia:** Semanas 9 a 12 · **Texto guía:** *Operating Systems: Three Easy Pieces* (OSTEP), Parte II (caps. 25–34).

En este módulo se estudia la programación multihilo y los desafíos fundamentales de la concurrencia —condiciones de carrera, exclusión mutua, orden de ejecución e interbloqueos— junto con las tres primitivas clásicas de sincronización: **locks**, **variables de condición** y **semáforos**.

:::info[Cobertura actual de notas de clase]
Cinco de los seis temas del módulo cuentan con notas de clase completas, guías de código y cuatro cuadernos experimentales de contadores concurrentes. El tema **Problemas comunes de concurrencia (OSTEP, cap. 32)** está marcado como **pendiente de notas de clase**, pero dispone de sus diapositivas, lista de reproducción en YouTube y lectura del texto guía.
:::

## Ruta de estudio del módulo

| Semana | Tema | Notas de clase | Diapositivas | Texto guía (OSTEP) | Videos | Práctica / Código |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 9 | Hilos y API POSIX (`pthreads`) | [Hilos y API POSIX](./01-hilos-api-posix.md) | [Hilos](https://docs.google.com/presentation/d/129M_fpGZWgHyCthXFAKBpJ6azSWukq9w4QVpy9kB2-U/edit#slide=id.p) | [Cap. 25](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-concurrency.pdf) · [Cap. 26](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf) · [Cap. 27](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf) | [Lista Hilos](https://www.youtube.com/playlist?list=PLlTZ99qnw3zLg6YP6nqKkKduMZfWrJN1o) | [Ejemplos C/Python](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_14/ejemplos) · [`x86.py`](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_14/simulacion) |
| 10 | Locks (exclusión mutua) | [Locks](./02-locks.md) | [Locks](https://docs.google.com/presentation/d/1H1ZU-b_0DvwgNO8XeUzqAAq98M6BupGSLpDoCvMiFls/edit#slide=id.p) | [Cap. 28](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf) | [Lista Locks](https://www.youtube.com/playlist?list=PLlTZ99qnw3zK0ulqmazBNmpQvTeW2_L_p) | [Ejemplos x86/Python](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_15/ejemplos) |
| 10 | Estructuras de datos basadas en locks | [Estructuras con locks](./03-estructuras-datos-locks.md) | [Estructuras](https://docs.google.com/presentation/d/1ihR6mCKtJHko3qXcTvCmVx4umy0owtGcl1Mvj7W-cBs/edit#slide=id.p) | [Cap. 29](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf) | [Lista Estructuras](https://www.youtube.com/playlist?list=PLlTZ99qnw3zLn37QZ4AYezHSjpMxp7lci) | [Notebooks experimentales](./experimentos-contadores/01-contador-sin-locks.md) · [Código C](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_16/ejemplos) |
| 11 | Variables de condición | [Variables de condición](./04-variables-condicion.md) | [Variables de Condición](https://docs.google.com/presentation/d/1cjTIQaggdpic5Glf69ATlHmuaRTP2GqNk9vM6PYKVcE/edit#slide=id.p) | [Cap. 30](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf) | [Lista Variables de Condición](https://www.youtube.com/playlist?list=PLlTZ99qnw3zIOigZ-JTwX-9qGI-BI8BR9) | [Ejemplos join y P/C](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_17/ejemplos) |
| 11–12 | Semáforos y problemas clásicos | [Semáforos](./05-semaforos.md) | [Semáforos](https://docs.google.com/presentation/d/1Vwoo_bZgfA-PTYtScMdYvCEGVDPSzv-8jhbSPOzPg4U/edit#slide=id.p) | [Cap. 31](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf) | [Lista Semáforos](https://www.youtube.com/playlist?list=PLlTZ99qnw3zI3hhEjgrCCwtydve2I3cnG) | [Ejemplos Partes 1–3](https://github.com/udea-so/apuntes_2026-2_SO-virtual/tree/main/clase_18/ejemplos) |
| 12 | Problemas comunes de concurrencia | [Problemas de concurrencia *(pendiente)*](./06-problemas-concurrencia.md) | [Problemas de Concurrencia](https://docs.google.com/presentation/d/11THl6IdcnMKTr7Z7p10qOPBusgosATZrRSXAkPt-IFQ/edit#slide=id.p) | [Cap. 32](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf) · [Cap. 34](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-dialogue.pdf) | [Lista Problemas de Concurrencia](https://www.youtube.com/playlist?list=PLlTZ99qnw3zI9gQ4H6mnop3-0BTxo1UDm) | — |

## Bibliografía complementaria del módulo

- **Silberschatz, Galvin & Gagne**, *Operating System Concepts* (10.ª ed.), caps. 4, 6 y 7 (hilos, herramientas y ejemplos de sincronización).
- **Allen B. Downey**, *The Little Book of Semaphores* (patrones y problemas clásicos de sincronización).
- **Artículos fundamentales citados en OSTEP:** Dijkstra (1968, sistema *THE*), Hoare (1974, monitores), Lampson & Redell (1980, Mesa), Mellor-Crummey & Scott (1991, *ticket locks*), Michael & Scott (1998, colas concurrentes).
- **Documentación del kernel de Linux:** *False Sharing* ([docs.kernel.org](https://docs.kernel.org/kernel-hacking/false-sharing.html)) y páginas de manual (`man pthreads`, `man sem_overview`).
