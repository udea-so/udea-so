// @ts-check

import { themes as prismThemes } from "prism-react-renderer";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: "Sistemas Operativos",
  tagline: "Ingeniería de Sistemas · Universidad de Antioquia",
  favicon: "img/Tux.svg",

  url: "https://udea-so.github.io",
  baseUrl: "/udea-so/",

  organizationName: "udea-so",
  projectName: "udea-so",
  deploymentBranch: "gh-pages",

  onBrokenLinks: "throw",

  i18n: {
    defaultLocale: "es",
    locales: ["es"],
  },

  markdown: {
    mermaid: true,
    hooks: {
      onBrokenMarkdownLinks: "warn",
    },
  },

  future: {
    v4: true,
    faster: true,
  },

  presets: [
    [
      "classic",
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: "./sidebars.js",
          editUrl: "https://github.com/udea-so/udea-so/tree/main/",
          remarkPlugins: [remarkMath],
          rehypePlugins: [rehypeKatex],
        },
        blog: false,
        theme: {
          customCss: "./src/css/custom.css",
        },
      }),
    ],
  ],

  themes: [
    "@docusaurus/theme-mermaid",
    [
      "@easyops-cn/docusaurus-search-local",
      {
        hashed: true,
        language: ["es"],
        indexBlog: false,
        highlightSearchTermsOnTargetPage: true,
      },
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      image: "img/Escudo-UdeA.svg",
      navbar: {
        title: "Sistemas Operativos",
        logo: {
          alt: "Logo del curso de Sistemas Operativos UdeA",
          src: "img/Tux.svg",
        },
        items: [
          {
            type: "docSidebar",
            sidebarId: "teoriaSidebar",
            position: "left",
            label: "Teoría",
          },
          {
            to: "/docs/teoria/temario",
            label: "Temario",
            position: "left",
          },
          {
            type: "docSidebar",
            sidebarId: "laboratorioSidebar",
            position: "left",
            label: "Laboratorio",
          },
          {
            href: "https://github.com/udea-so/udea-so",
            position: "right",
            className: "header--github-link",
            "aria-label": "Repositorio en GitHub",
          },
          {
            className: "navbar__youtube navbar__icon",
            "aria-label": "Canal de YouTube del curso",
            href: "https://www.youtube.com/channel/UCZuMEsHy5jdZtdtJtDWoACQ",
            position: "right",
          },
        ],
      },
      footer: {
        style: "dark",
        links: [
          {
            title: "Curso",
            items: [
              {
                label: "Teoría",
                to: "/docs/teoria/intro-teoria",
              },
              {
                label: "Temario (16 semanas)",
                to: "/docs/teoria/temario",
              },
              {
                label: "Laboratorio",
                to: "/docs/laboratorio/intro-laboratorio",
              },
            ],
          },
          {
            title: "Recursos",
            items: [
              {
                label: "Texto guía OSTEP",
                href: "https://pages.cs.wisc.edu/~remzi/OSTEP/",
              },
              {
                label: "Canal de YouTube del curso",
                href: "https://www.youtube.com/channel/UCZuMEsHy5jdZtdtJtDWoACQ",
              },
              {
                label: "Repositorio de apuntes y código",
                href: "https://github.com/udea-so/apuntes_2026-2_SO-virtual",
              },
            ],
          },
          {
            title: "Comunidad",
            items: [
              {
                label: "GitHub udea-so/udea-so",
                href: "https://github.com/udea-so/udea-so",
              },
              {
                label: "Organización udea-so",
                href: "https://github.com/udea-so",
              },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} Sistemas Operativos · Ingeniería de Sistemas, Universidad de Antioquia. Construido con Docusaurus.`,
      },
      prism: {
        theme: prismThemes.github,
        darkTheme: prismThemes.dracula,
        additionalLanguages: ["c", "bash", "makefile", "python", "diff", "nasm"],
      },
    }),

  stylesheets: [
    {
      href: "https://cdn.jsdelivr.net/npm/katex@0.16.47/dist/katex.min.css",
      type: "text/css",
      integrity:
        "sha384-nH0MfJ44wi1dd7w6jinlyBgljjS8EJAh2JBoRad8a3VDw2K69vfaaqm4WnR+gXtA",
      crossorigin: "anonymous",
    },
  ],

  plugins: [
    [
      "@docusaurus/plugin-ideal-image",
      {
        quality: 70,
        max: 1030,
        min: 640,
        steps: 2,
        disableInDev: false,
      },
    ],
    [
      "@docusaurus/plugin-client-redirects",
      {
        redirects: [
          {
            from: "/docs/teoria/content/modulo1",
            to: "/docs/teoria/content/modulo-1-cpu",
          },
          {
            from: "/docs/teoria/content/modulo2",
            to: "/docs/teoria/content/modulo-2-memoria",
          },
          {
            from: "/docs/teoria/content/modulo3",
            to: "/docs/teoria/content/modulo-3-concurrencia",
          },
          {
            from: "/docs/teoria/content/modulo4",
            to: "/docs/teoria/content/modulo-4-persistencia",
          },
        ],
      },
    ],
  ],
};

export default config;
