#!/usr/bin/env python3
"""
import_notebooks.py — Convierte notebooks Jupyter (.ipynb) del repositorio
fuente de apuntes a páginas Markdown compatibles con Docusaurus (MDX v3),
extrayendo sus imágenes a rutas relativas e insertando frontmatter YAML y una
admonición :::tip con enlaces directos a GitHub y Google Colab.

Uso típico:
  python scripts/import_notebooks.py --source "D:\\UdeA\\2026-2\\repos\\apuntes_2026-2_SO-virtual"
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from typing import Dict, List

import nbformat
from nbconvert import MarkdownExporter

GITHUB_REPO = "udea-so/apuntes_2026-2_SO-virtual"
GITHUB_BRANCH = "main"

DEFAULT_NOTEBOOKS: List[Dict[str, object]] = [
    {
        "rel_path": "clase_16/ejemplos/counters/counter_without_locks/pruebas_contador_sin_locks.ipynb",
        "dest_rel": "docs/teoria/content/modulo-3-concurrencia/experimentos-contadores/01-contador-sin-locks.md",
        "title": "Experimento 1: Contador sin locks",
        "sidebar_position": 1,
        "description": "Análisis experimental de condiciones de carrera y tiempos en un contador concurrente sin exclusión mutua (OSTEP, cap. 29).",
    },
    {
        "rel_path": "clase_16/ejemplos/counters/precise_counter/pruebas_contador_preciso.ipynb",
        "dest_rel": "docs/teoria/content/modulo-3-concurrencia/experimentos-contadores/02-contador-preciso.md",
        "title": "Experimento 2: Contador preciso (con mutex)",
        "sidebar_position": 2,
        "description": "Análisis experimental de escalabilidad y tiempos de un contador protegido por un único mutex POSIX (OSTEP, cap. 29).",
    },
    {
        "rel_path": "clase_16/ejemplos/counters/sloppy_counter/pruebas_contador_aproximado.ipynb",
        "dest_rel": "docs/teoria/content/modulo-3-concurrencia/experimentos-contadores/03-contador-aproximado.md",
        "title": "Experimento 3: Contador aproximado (sloppy counter)",
        "sidebar_position": 3,
        "description": "Análisis experimental del contador aproximado variando número de hilos y umbral S (OSTEP, cap. 29).",
    },
    {
        "rel_path": "clase_16/ejemplos/counters/comparison/comparacion_contadores.ipynb",
        "dest_rel": "docs/teoria/content/modulo-3-concurrencia/experimentos-contadores/04-comparacion-contadores.md",
        "title": "Experimento 4: Comparación de contadores y false sharing",
        "sidebar_position": 4,
        "description": "Comparación experimental entre contador preciso y aproximado con y sin alineación de caché para evitar false sharing (OSTEP, cap. 29).",
    },
]


def sanitize_mdx(markdown: str) -> str:
    """Escapa patrones problemáticos para MDX v3 fuera de bloques de código."""
    # 1. Eliminar bloques <style ...>...</style> completos (salidas HTML de pandas) antes de procesar líneas
    markdown = re.sub(r"<style[^>]*>.*?</style>", "", markdown, flags=re.DOTALL)
    # 2. Eliminar comentarios HTML y wrappers <div> de pandas
    markdown = re.sub(r"<!--.*?-->", "", markdown, flags=re.DOTALL)
    markdown = re.sub(r"</?div[^>]*>", "", markdown)
    # 3. Normalizar atributos de tablas HTML de pandas para JSX/MDX
    markdown = markdown.replace('border="1" class="dataframe"', 'className="dataframe"')
    markdown = re.sub(r'\s+style="[^"]*"', "", markdown)

    lines = markdown.splitlines()
    out: List[str] = []
    in_fence = False
    fence_marker = ""

    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif stripped.startswith(fence_marker):
                in_fence = False
                fence_marker = ""
            out.append(line)
            continue

        if not in_fence:
            # Escapar < seguido de dígito (no etiqueta HTML válida)
            line = re.sub(r"<(?=\d)", "&lt;", line)
            # Evitar referencias a fechas específicas de ejecución si existieran
            line = re.sub(
                r"\b\d{1,2}/\d{1,2}/20\d{2}\b",
                "la ejecución de referencia",
                line,
            )

        out.append(line)

    text = "\n".join(out)
    # Normalizar triples saltos de línea
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def convert_notebook(
    source_root: Path,
    repo_root: Path,
    spec: Dict[str, object],
) -> Path:
    rel_path = str(spec["rel_path"]).replace("\\", "/")
    nb_path = source_root / rel_path
    if not nb_path.exists():
        raise FileNotFoundError(f"No se encontró el notebook: {nb_path}")

    dest_md = repo_root / str(spec["dest_rel"])
    dest_dir = dest_md.parent
    img_subdir_name = f"{dest_md.stem}_files"
    img_dir = dest_dir / img_subdir_name
    dest_dir.mkdir(parents=True, exist_ok=True)
    img_dir.mkdir(parents=True, exist_ok=True)

    nb = nbformat.read(nb_path, as_version=4)
    exporter = MarkdownExporter()
    resources = {"output_files_dir": img_subdir_name}
    body, res = exporter.from_notebook_node(nb, resources=resources)

    # Guardar imágenes extraídas en el subdirectorio relativo junto al .md
    outputs = res.get("outputs", {})
    for filename, data in outputs.items():
        out_path = dest_dir / filename
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(data, bytes):
            if not out_path.exists() or out_path.read_bytes() != data:
                out_path.write_bytes(data)
        else:
            text_data = str(data)
            if not out_path.exists() or out_path.read_text(encoding="utf-8") != text_data:
                out_path.write_text(text_data, encoding="utf-8")

    # Normalizar barras en enlaces de imágenes generadas en Windows
    body = body.replace(f"({img_subdir_name}\\", f"(./{img_subdir_name}/")
    body = body.replace(f"({img_subdir_name}/", f"(./{img_subdir_name}/")
    body = sanitize_mdx(body)

    github_url = f"https://github.com/{GITHUB_REPO}/blob/{GITHUB_BRANCH}/{rel_path}"
    colab_url = f"https://colab.research.google.com/github/{GITHUB_REPO}/blob/{GITHUB_BRANCH}/{rel_path}"

    title = str(spec["title"])
    position = int(spec["sidebar_position"])
    description = str(spec["description"])

    header = f"""---
title: "{title}"
sidebar_position: {position}
description: "{description}"
---

![Built with AI](https://img.shields.io/badge/Built%20with-AI-blue.svg)

:::caution[En revisión]
Este cuaderno experimental fue convertido automáticamente a partir del notebook original del curso y se encuentra en revisión editorial por parte del equipo docente.
:::

:::tip[Notebook interactivo y código fuente]
Este documento corresponde al análisis experimental del **Módulo 3 (Estructuras de datos basadas en locks — OSTEP, cap. 29)**.

- [Ver notebook original (`.ipynb`) en GitHub]({github_url})
- [Abrir en Google Colab]({colab_url})
- [Volver a las notas de Estructuras de datos basadas en locks](../03-estructuras-datos-locks.md)
:::

"""

    footer = """
---

:::info[Nota de transparencia]
Página generada automáticamente con `scripts/import_notebooks.py` a partir de los cuadernos experimentales del curso, bajo supervisión docente. Si identifica alguna inconsistencia en los datos o gráficas, por favor infórmela al docente o abra un *issue* en el repositorio.
:::
"""

    dest_md.write_text(header + body + footer, encoding="utf-8")
    return dest_md


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convierte notebooks .ipynb del repositorio de apuntes a páginas Markdown de Docusaurus."
    )
    parser.add_argument(
        "--source",
        default=r"D:\UdeA\2026-2\repos\apuntes_2026-2_SO-virtual",
        help="Ruta local del repositorio fuente apuntes_2026-2_SO-virtual (solo lectura).",
    )
    parser.add_argument(
        "--repo-root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Ruta raíz del repositorio destino udea-so.",
    )
    args = parser.parse_args()

    source_root = Path(args.source)
    repo_root = Path(args.repo_root)

    if not source_root.exists():
        print(f"ERROR: No existe la ruta fuente: {source_root}", file=sys.stderr)
        return 1

    for spec in DEFAULT_NOTEBOOKS:
        out = convert_notebook(source_root, repo_root, spec)
        print(f"Convertido: {out.relative_to(repo_root)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
