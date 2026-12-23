# Sitio Web — Sistemas Operativos (Universidad de Antioquia)

Sitio web de material de estudio complementario para el curso de **Sistemas Operativos** (Ingeniería de Sistemas, Universidad de Antioquia), construido con [Docusaurus 3](https://docusaurus.io/) y desplegado en GitHub Pages.

- **Sitio publicado:** https://udea-so.github.io/udea-so/
- **Repositorio de código y apuntes base:** https://github.com/udea-so/apuntes_2026-2_SO-virtual
- **Texto guía:** *Operating Systems: Three Easy Pieces* (OSTEP) — https://pages.cs.wisc.edu/~remzi/OSTEP/

## Requisitos locales

- **Node.js `>= 20.0`** y **npm `>= 10`**.
- *(Opcional, solo para regenerar páginas desde notebooks `.ipynb`)* **Python 3.10+** con `nbconvert` y `nbformat`.

## Comandos principales

```bash
# Instalar dependencias
npm ci

# Iniciar servidor local de desarrollo con recarga en vivo
npm start

# Verificar sintaxis MDX antes de compilar
npx docusaurus-mdx-checker

# Compilar versión estática en build/ (falla ante enlaces rotos)
npm run build

# Previsualizar localmente el sitio compilado
npm run serve
```

## Estructura del contenido

El sitio está diseñado para ser **agnóstico al semestre** (organizado en 16 semanas: 2 sesiones de teoría y 1 de laboratorio por semana):

```text
docs/
├── teoria/
│   ├── intro-teoria.md           # Presentación, metodología, bibliografía y docentes
│   ├── temario.md                # Cronograma de referencia (16 semanas)
│   └── content/
│       ├── modulo-1-cpu/         # Virtualización de CPU + taller de planificación
│       ├── modulo-2-memoria/     # Virtualización de memoria
│       ├── modulo-3-concurrencia/# Concurrencia, sincronización y experimentos
│       └── modulo-4-persistencia/# Persistencia (diapositivas, videos y texto guía)
└── laboratorio/
    ├── intro-laboratorio.md
    ├── practicas/
    ├── recursos/
    └── tutoriales/
```

## Cómo añadir o actualizar apuntes

1. Agregue o edite los archivos Markdown dentro del módulo correspondiente en `docs/teoria/content/`. Los menús laterales se generan automáticamente a partir de la estructura de carpetas y los archivos `_category_.json` / `sidebar_position`.
2. Mantenga el material **libre de fechas calendario o referencias a un semestre específico** (use numeración por módulo y semana).
3. Para importar notebooks Jupyter (`.ipynb`) como páginas Markdown con enlaces directos a GitHub y Google Colab, ejecute:

   ```bash
   python scripts/import_notebooks.py --help
   ```

4. Antes de abrir un Pull Request a `main`, verifique que `npx docusaurus-mdx-checker` y `npm run build` terminen sin errores.

## Despliegue

Al integrar cambios en `main`, el flujo de GitHub Actions (`.github/workflows/deploy.yml`) compila automáticamente el sitio y lo publica en GitHub Pages.
