---
title: "Módulo 4: Persistencia"
sidebar_position: 0
description: "Material de estudio del Módulo 4 (Persistencia: E/S, discos duros, RAID, sistemas de archivos, FFS, consistencia y SSD) — Semanas 13 a 16."
---

# Módulo 4: Persistencia

**Semanas de referencia:** Semanas 13 a 16 · **Texto guía:** *Operating Systems: Three Easy Pieces* (OSTEP), Parte III (caps. 35–46).

:::info[Notas de clase pendientes]
Este módulo aún **no cuenta con notas de clase complementarias** redactadas en formato de apunte. Mientras se desarrollan, utilice los **videos de clase**, las **diapositivas** y los **capítulos del texto guía (OSTEP)** organizados a continuación.
:::

## 1. Dispositivos de Entrada/Salida y Discos Duros (Semana 13)

Hacer persistente la información que procesamos en un computador requiere la asistencia de los subsistemas de E/S y almacenamiento del sistema operativo (discos duros, memorias flash, unidades de estado sólido, etc.). En esta semana se exploran los dispositivos de entrada y salida en general y el funcionamiento físico y de planificación de los discos duros magnéticos.

### Dispositivos de Entrada/Salida

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?si=aGkDkrKTnJryOcEW&amp;list=PLlTZ99qnw3zI9gQ4H6mnop3-0BTxo1UDm" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

<details>
  <summary><strong>Material de apoyo — Dispositivos de E/S</strong></summary>

  #### Presentaciones

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vQigXP6ph13Nx98d_OCI-WOBxEC4SqfTP-rxmSQSyIsvnDzJQiP1i2WEa8w8Lw7UFNKq-hDZ_Z1FmYC/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

  #### Texto guía (OSTEP)

  - **Capítulo 35:** *Part III — Persistence* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-persistence.pdf))
  - **Capítulo 36:** *I/O Devices* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-devices.pdf))

</details>

### Discos Duros (HDD)

:::note[Video de clase]
No hay lista de reproducción publicada para esta sesión; apóyese en las diapositivas y en el capítulo 37 de OSTEP.
:::

<details>
  <summary><strong>Material de apoyo — Discos Duros</strong></summary>

  #### Presentaciones

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vSe2zzZSAVOomwTuhRdgTP1ZqXrtbksY9g3Y_34jMEq5S_WSvvoFk-3lPD4PVHHSsIPv24OPxBK38er/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

  #### Texto guía (OSTEP)

  - **Capítulo 37:** *Hard Disk Drives* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf))

</details>

---

## 2. RAID e Interfaz de los Sistemas de Archivos (Semana 14)

En esta semana se analizan los arreglos redundantes de discos independientes (**RAID**) —y sus compromisos entre capacidad, confiabilidad y desempeño— así como la interfaz de programación de **archivos y directorios** en sistemas tipo Unix/POSIX.

### RAID

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?si=o3y1jb0MHT081vDc&amp;list=PLlTZ99qnw3zI89p5Xujpax_9ZvY43s58S" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

<details>
  <summary><strong>Material de apoyo — RAID</strong></summary>

  #### Presentaciones

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vTdf4qs01o1lkCWzVHLPzWG1TXVl46aaRjbRHd66lkH4SNgzkAuAVwqp1vbu_9NWUNYUG9NAdRv75jL/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

  #### Texto guía (OSTEP)

  - **Capítulo 38:** *Redundant Arrays of Inexpensive Disks (RAIDs)* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-raid.pdf))

</details>

### Archivos y Directorios

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?si=HhR6aBKGfkh2bZNf&amp;list=PLlTZ99qnw3zLyrJCAzMSep6TH0_w5M29K" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

<details>
  <summary><strong>Material de apoyo — Archivos y Directorios</strong></summary>

  #### Presentaciones

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vQHLvbz-VBylB-2yY9KC36KMhfJFAI6MfhAiPaoNM0EYRuTQtfhXR_6ugkmSw-p-NXv_ob5I10u5QOs/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

  #### Texto guía (OSTEP)

  - **Capítulo 39:** *Interlude: Files and Directories* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf))

</details>

---

## 3. Implementación de Sistemas de Archivos y FFS (Semana 15)

En esta semana se estudia cómo se organizan las estructuras en disco de un sistema de archivos (superbloque, mapas de bits, *inodes* y bloques de datos) y cómo el **Fast File System (FFS)** explota la localidad para mejorar drásticamente el desempeño.

### Implementación de Sistemas de Archivos

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?si=daI8V-l-ToItKLfh&amp;list=PLlTZ99qnw3zI9UQJusHqBrfGTpVRfL8qT" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

<details>
  <summary><strong>Material de apoyo — Implementación de Sistemas de Archivos</strong></summary>

  #### Presentaciones

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vQLwm8DVbYbELDTYRZKUK7u047DIOAKYOf0dwHQh6LZMdROjQtGMYwbuNzKqs_ihUst3iQPPSOLn2lF/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

  #### Texto guía (OSTEP)

  - **Capítulo 40:** *File System Implementation* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf))

</details>

### Fast File System (FFS)

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?si=FXdH4nMIQ8MqHQ3G&amp;list=PLlTZ99qnw3zLoj96ZGH268RRuh7Wqvdd0" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

<details>
  <summary><strong>Material de apoyo — Fast File System</strong></summary>

  #### Presentaciones

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vSJrlall6Q0tcFhMLAvEjN1Zn4SxuR9US2RCi6ph0af-Z4ztLI69taCh8tMtcM3u8wbXjJEs1sLeaig/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

  #### Texto guía (OSTEP)

  - **Capítulo 41:** *Locality and The Fast File System* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ffs.pdf))

</details>

---

## 4. Consistencia ante Fallos y Unidades SSD (Semana 16)

Para cerrar el curso se estudian los mecanismos que garantizan la integridad del sistema de archivos ante fallos de energía (`fsck` y *journaling*) y las particularidades internas de las unidades de estado sólido (**SSD** basadas en memoria flash).

### Consistencia: `fsck` y *Journaling*

#### Parte 1

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?si=sdZ1fF6Id5zkHMGU&amp;list=PLlTZ99qnw3zJEGflW2K0mA7HtFB_cZ3LZ" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

#### Parte 2

<p align="center">
<iframe width="560" height="315" src="https://www.youtube.com/embed/videoseries?si=2Vj3gdi23DZ4p1PB&amp;list=PLlTZ99qnw3zJNCRW6pYT-EKDlyJOcCNCA" title="YouTube video player" frameBorder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen></iframe>
</p>

<details>
  <summary><strong>Material de apoyo — Consistencia</strong></summary>

  #### Presentaciones

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vQzLBnoCT3BoNH_gc_WvFqUuNB52lt9ITbF9jwKXrGppKl3SRZu4bDqLIxM0uhayhVa7Rb0QKCY_4V7/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

  #### Texto guía (OSTEP)

  - **Capítulo 42:** *Crash Consistency: FSCK and Journaling* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-journaling.pdf))

</details>

### Unidades de Estado Sólido (SSD)

:::note[Video de clase]
No hay lista de reproducción publicada para esta sesión; apóyese en las diapositivas y en los capítulos 44 y 46 de OSTEP.
:::

<details>
  <summary><strong>Material de apoyo — SSD</strong></summary>

  #### Presentaciones

  <p align="center">
  <iframe src="https://docs.google.com/presentation/d/e/2PACX-1vRDULHqQJjoC0LB8lB0eiQyrQ-I5r_Pmfn858_piQRYIDrvrvJqoOzmGG8_ldii0mZPw7W1G1P5pBWt/embed?start=false&loop=false&delayms=3000" frameBorder="0" width="480" height="299" allowFullScreen></iframe>
  </p>

  #### Texto guía (OSTEP)

  - **Capítulo 44:** *Flash-based SSDs* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ssd.pdf))
  - **Capítulo 46:** *Summary Dialogue on Persistence* ([PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/file-dialogue.pdf))

</details>

## Bibliografía complementaria del módulo

- **Silberschatz, Galvin & Gagne**, *Operating System Concepts* (10.ª ed.), caps. 11–15 (almacenamiento masivo, sistemas de E/S e implementación de sistemas de archivos).
- **Tanenbaum & Bos**, *Modern Operating Systems* (4.ª ed.), caps. 4–5 (sistemas de archivos y entrada/salida).
