---
title: "Problemas comunes de concurrencia"
sidebar_position: 6
description: Material de estudio sobre errores frecuentes en programación concurrente (violaciones de atomicidad, violaciones de orden y deadlocks) — OSTEP, caps. 32 y 34.
---

# Problemas comunes de concurrencia

**Módulo 3 · Semana 12** · **Texto guía:** OSTEP, cap. 32 (*Common Concurrency Problems*) y cap. 34 (*Summary Dialogue on Concurrency*).

:::info[Notas de clase pendientes]
Este tema forma parte del cierre del Módulo 3, pero actualmente **no cuenta con notas de clase complementarias** derivadas de sesión. Mientras se elaboran, utilice el material oficial del curso (videos, diapositivas y lecturas de OSTEP) listado a continuación.
:::

## Temas clave del capítulo (OSTEP, cap. 32)

Basado en el estudio empírico de Lu et al. (ASPLOS 2008) sobre errores reales en aplicaciones concurrentes de gran escala (MySQL, Apache, Mozilla, OpenOffice):

1. **Errores sin interbloqueo (*non-deadlock bugs*):**
   - **Violaciones de atomicidad (*atomicity-violation bugs*):** una región que asumía ejecutarse de forma atómica no está protegida por un lock.
   - **Violaciones de orden (*order-violation bugs*):** se viola el orden esperado entre dos accesos de memoria de hilos distintos (se corrige con variables de condición o semáforos).
2. **Errores de interbloqueo (*deadlock bugs*):**
   - Las **cuatro condiciones necesarias** de Coffman para que ocurra un *deadlock*: exclusión mutua, retención y espera (*hold-and-wait*), no apropiación (*no preemption*) y espera circular (*circular wait*).
   - Estrategias de prevención rompiendo alguna de las cuatro condiciones (por ejemplo, ordenamiento total/parcial de adquisición de locks o `pthread_mutex_trylock`).

## Videos de clase

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?si=d-YgsRa581rZiJbU&amp;list=PLlTZ99qnw3zI3hhEjgrCCwtydve2I3cnG" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

## Material de apoyo

- **Diapositivas:** [Problemas de Concurrencia (Google Slides)](https://docs.google.com/presentation/d/11THl6IdcnMKTr7Z7p10qOPBusgosATZrRSXAkPt-IFQ/edit#slide=id.p)
- **Texto guía (OSTEP):**
  - [Capítulo 32 — *Common Concurrency Problems* (PDF)](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf)
  - [Capítulo 34 — *Summary Dialogue on Concurrency* (PDF)](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-dialogue.pdf)
- **Lista de reproducción complementaria:** [Problemas de concurrencia (YouTube)](https://www.youtube.com/playlist?list=PLlTZ99qnw3zI9gQ4H6mnop3-0BTxo1UDm)

<details>
  <summary><strong>Ver presentación embebida</strong></summary>

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vRAufK3DABWxMjgkw5JttUo0gCkXYOfzbFzRlgYYils1JKEiFTsFTeprHKJ9h0SM-BGvyyn_TJbOMMW/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

</details>

## Referencias complementarias

- **Lu, S., Park, S., Seo, E. y Zhou, Y.**, *"Learning from Mistakes — A Comprehensive Study on Real World Concurrency Bug Characteristics"*, ASPLOS 2008.
- **Silberschatz, Galvin & Gagne**, *Operating System Concepts* (10.ª ed.), cap. 8 (*Deadlocks*).
