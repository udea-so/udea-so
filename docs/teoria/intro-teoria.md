---
sidebar_position: 1
sidebar_label: Sobre la teoría
description: Presentación, objetivos, metodología y bibliografía de la parte teórica del curso de Sistemas Operativos.
---

# Sistemas Operativos — Teoría

## Sobre el curso

El curso de **Sistemas Operativos** (Ingeniería de Sistemas, Universidad de Antioquia) es un curso teórico-práctico cuya finalidad es comprender el funcionamiento interno de un sistema operativo moderno y desarrollar habilidades de programación a nivel de sistema.

La asignatura sigue un formato estándar de **16 semanas**, con **dos sesiones de teoría** (2 horas cada una) y **una sesión de laboratorio** (2 horas) por semana. Los horarios específicos, fechas de evaluaciones y enlaces de entrega se publican en la plataforma oficial del curso para cada periodo académico.

## Objetivos del curso

:::info[Objetivo general]
Estudiar los principios fundamentales de los sistemas operativos —**virtualización**, **concurrencia** y **persistencia**— para comprender cómo administran los recursos de hardware y proveen abstracciones seguras y eficientes a los programadores de aplicaciones.
:::

Al finalizar el curso, usted estará en capacidad de:

- Explicar cómo el sistema operativo virtualiza la **CPU** mediante procesos, ejecución directa limitada y políticas de planificación (FCFS, SJF, STCF, RR y MLFQ).
- Analizar los mecanismos y políticas de **virtualización de memoria**: espacios de direcciones, reubicación dinámica (*base & bounds*), segmentación, paginación, TLB, *swapping* y políticas de reemplazo.
- Diseñar y depurar programas **concurrentes** usando hilos POSIX (`pthreads`), *locks*, estructuras de datos concurrentes, variables de condición y semáforos, evitando condiciones de carrera e interbloqueos (*deadlocks*).
- Comprender los fundamentos de la **persistencia**: dispositivos de E/S, discos, RAID, sistemas de archivos y consistencia ante fallos.

## Estructura por módulos

| Módulo | Semanas de referencia | Tema central | Estado de notas de clase |
| :--- | :---: | :--- | :--- |
| **Módulo 1** | Semanas 1–4 | Virtualización de CPU | Completo (notas de clase, simuladores y taller) |
| **Módulo 2** | Semanas 5–8 | Virtualización de Memoria | Completo salvo *Tablas de páginas multinivel* (disponible en diapositivas, videos y OSTEP) |
| **Módulo 3** | Semanas 9–12 | Concurrencia | Completo salvo *Problemas comunes de concurrencia* (disponible en diapositivas, videos y OSTEP) |
| **Módulo 4** | Semanas 13–16 | Persistencia | Diapositivas, videos y lecturas OSTEP disponibles (notas de clase pendientes) |

## Cómo usar este material

Este sitio reúne material complementario de estudio pensado para trabajar en conjunto con las sesiones de clase:

1. **Lectura del texto guía (OSTEP):** cada tema enlaza directamente los capítulos PDF gratuitos de *Operating Systems: Three Easy Pieces*.
2. **Diapositivas y videos:** cada módulo mantiene el acceso a las presentaciones de clase y a las listas de reproducción del canal de YouTube del curso.
3. **Notas de clase:** resúmenes estructurados con diagramas, fórmulas, pruebas de escritorio, comandos de simuladores y ejemplos en C/Python para reforzar los conceptos vistos en sesión.

Consulte el [Temario del curso](./temario.md) para ver la ruta completa semana a semana.

## Interacción comunicativa

- Correo institucional del docente
- Plataforma virtual del curso (Moodle / Ude@)

## Docentes

- Danny Alexandro Múnera Ramírez
- Jheyson Argiro López Restrepo
- Ronal Davilmar Montoya Montoya
- Henry Alberto Arcila Ramírez
- Johnny Alexander Aguirre Morales
- Juan Felipe Gallo Rendón

## Bibliografía

### Texto guía

- Remzi H. Arpaci-Dusseau y Andrea C. Arpaci-Dusseau, ***Operating Systems: Three Easy Pieces*** (OSTEP), Arpaci-Dusseau Books, disponible en línea de forma gratuita en [ostep.org](https://pages.cs.wisc.edu/~remzi/OSTEP/).

### Textos complementarios

- Avi Silberschatz, Peter Baer Galvin y Greg Gagne, ***Operating System Concepts*** (10.ª ed.) / *Operating System Concepts Essentials*, John Wiley & Sons.
- Andrew S. Tanenbaum y Herbert Bos, ***Modern Operating Systems***, 4.ª ed., Pearson.
- Randal E. Bryant y David R. O'Hallaron, ***Computer Systems: A Programmer's Perspective*** (CS:APP), 3.ª ed., Pearson.
- Robert Love, ***Linux Kernel Development***, 3.ª ed., Addison-Wesley Professional.
- Allen B. Downey, ***The Little Book of Semaphores***, Green Tea Press.
