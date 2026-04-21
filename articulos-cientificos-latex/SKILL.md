---
name: articulos-cientificos-latex
description: Crear artículos científicos completos en LaTeX con normas APA 7ª edición, estructura académica rigurosa, márgenes correctos y tablas elegantes. UTILIZA ESTA SKILL SIEMPRE que el usuario quiera escribir un artículo científico, tesis, reporte académico, o paper universitario, incluso si no menciona explícitamente "LaTeX" o "APA". Genera código LaTeX compilable con todos los paquetes necesarios, asegurando portada profesional, resumen ejecutivo, objetivos, introducción, metodología, resultados, análisis, conclusiones y bibliografía con citaciones APA correctas.
---

# Artículos Científicos en LaTeX

Skill especializada para generar artículos científicos profesionales en LaTeX compilables directamente, con conformidad total a normas APA 7ª edición, márgenes estándar académicos y tablas elegantes.

## Propósito

Esta skill proporciona un flujo completo para convertir contenido científico a un archivo `.tex` listo para compilar en cualquier compilador LaTeX (pdflatex, xelatex, lualatex), asegurando:

- Estructura académica rigurosa (portada, resumen, objetivos, secciones, conclusión, bibliografía)
- Cumplimiento total de normas APA 7ª edición (espaciado, márgenes, citaciones, referencias)
- Márgenes estándar (2.54 cm / 1 pulgada) en todos los lados
- Tablas elegantes sin líneas excesivas, legibles y profesionales
- Compilabilidad garantizada en cualquier compilador LaTeX moderno
- Todas las dependencias incluidas en el preámbulo

## Cuándo usar esta skill

**SIEMPRE usa cuando:**
- El usuario pida escribir un artículo científico
- Solicite una tesis o trabajo académico
- Quiera un reporte técnico o paper universitario
- Pida estructurar contenido con portada, resumen, objetivos y conclusiones
- Solicite normas APA en un documento académico
- Quiera tablas elegantes en documento académico
- Mencione LaTeX o necesite convertir contenido a LaTeX

**NO necesita mencionarlo explícitamente** — si el contexto es académico/científico, activa esta skill.

---

## Estructura de un Artículo Científico en LaTeX

Cada artículo generado DEBE contener exactamente estos componentes en orden:

### 1. Preámbulo (paquetes y configuración)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf-8]{inputenc}
\usepackage[spanish]{babel}
\usepackage[margin=2.54cm]{geometry}
\usepackage{setspace}
\usepackage{times}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{array}
\usepackage{xcolor}
\usepackage{hyperref}
\usepackage{natbib}
\usepackage{fancyhdr}
\usepackage{lastpage}
\usepackage{ragged2e}
```

### 2. Configuración de espaciado y estilos
- Espaciado doble en todo el documento (excepto tablas y pies de página)
- Fuente: Times New Roman, 12pt
- Márgenes: 2.54 cm en todos los lados (verificado con geometry)
- Encabezados y números de página en estilo APA

### 3. Portada académica
Incluir: Título, autor, institución, fecha

### 4. Resumen ejecutivo (Abstract)
- Máximo 250 palabras
- Justificado
- Palabras clave (3-5)

### 5. Tabla de contenidos
Generada automáticamente con `\tableofcontents`

### 6. Secciones principales (estructura recomendada)
1. **Introducción** — Contexto y justificación del tema
2. **Objetivos** — Objetivo general y específicos (si aplica)
3. **Metodología** — Diseño, métodos, procedimientos
4. **Resultados** — Hallazgos principales
5. **Análisis de Resultados** — Interpretación de resultados
6. **Conclusiones** — Síntesis, implicaciones y futuras líneas
7. **Referencias** — Bibliografía en formato APA

### 7. Notas importantes sobre tablas
- Usar `\usepackage{booktabs}` para líneas elegantes
- Estructura: filas de encabezado con `\toprule`, datos con líneas internas mínimas, `\bottomrule`
- NO usar líneas verticales (| | |)
- Centrar datos numéricos, alinear a izquierda texto largo
- Incluir notas de tabla debajo si es necesario
- Numerar secuencialmente (Tabla 1, Tabla 2, etc.)

**Ejemplo de tabla elegante APA:**
```latex
\begin{table}[h]
\centering
\caption{Título descriptivo de la tabla.}
\label{tab:etiqueta}
\begin{tabular}{lcc}
\toprule
\textbf{Variable} & \textbf{Media (DE)} & \textbf{Rango} \\
\midrule
Variable 1 & 10.5 (2.3) & 5--15 \\
Variable 2 & 20.1 (4.7) & 10--30 \\
\bottomrule
\multicolumn{3}{l}{\small Nota. DE = Desviación estándar.} \\
\end{tabular}
\end{table}
```

### 8. Márgenes y verificación
- **CRÍTICO**: Usar `\usepackage[margin=2.54cm]{geometry}` — NO MODIFICAR
- Verificar en documento compilado que los márgenes sean exactos
- Si usa encabezados/pies con `fancyhdr`, asegurar que NO se salgan del margen

---

## Proceso paso a paso

### Paso 1: Capturar información del usuario

Antes de generar código, preguntar:

1. ¿Cuál es el título del artículo?
2. ¿Cuál es la institución/universidad?
3. ¿Quién es/son el/los autor/es?
4. ¿Cuál es la fecha de publicación?
5. ¿Cuál es el resumen/abstract (máx 250 palabras)?
6. ¿Cuáles son 3-5 palabras clave?
7. ¿Necesita tabla de contenidos?
8. ¿Cuál es la estructura de contenidos? (secciones principales)

**Si el usuario ya tiene contenido escrito**, extraer/reorganizar en las secciones apropiadas.

### Paso 2: Estructura del archivo .tex

```
main.tex (o [titulo].tex)
├── \documentclass{article}
├── \usepackage{...} [preámbulo completo]
├── \title{...}
├── \author{...}
├── \date{...}
├── \begin{document}
│   ├── \maketitle
│   ├── \begin{abstract}...\end{abstract}
│   ├── Palabras clave
│   ├── \tableofcontents
│   ├── \section{Introducción}...
│   ├── \section{Objetivos}... [si aplica]
│   ├── \section{Metodología}...
│   ├── \section{Resultados}...
│   ├── \section{Análisis de Resultados}...
│   ├── \section{Conclusiones}...
│   ├── \begin{thebibliography}...\end{thebibliography}
│   │   [O usar natbib + archivo .bib]
└── \end{document}
```

### Paso 3: Citaciones APA

**Formato inline:**
```latex
\cite{Autor2020}  % (Autor, 2020)
\citet{Autor2020} % Autor (2020)
```

**Bibliografía compilada automáticamente:**
```latex
\bibliographystyle{apalike}
\bibliography{referencias}  % archivo referencias.bib
```

**Si no hay archivo .bib, usar:**
```latex
\begin{thebibliography}{99}
\bibitem{Autor2020} Autor, A. (2020). \textit{Título del trabajo}. 
Editorial, ubicación.
\end{thebibliography}
```

### Paso 4: Verificación pre-entrega

Antes de entregar el archivo .tex, verificar:

- [ ] Todos los `\usepackage` están presentes en preámbulo
- [ ] Márgenes configurados a 2.54cm exactos
- [ ] Espaciado doble en documento (excepto notas de tabla)
- [ ] Fuente Times New Roman, 12pt
- [ ] Portada tiene título, autor, institución, fecha
- [ ] Resumen entre 150-250 palabras
- [ ] Palabras clave presentes (3-5)
- [ ] Todas las secciones están numeradas correctamente
- [ ] Tablas usan `\toprule, \midrule, \bottomrule` (sin líneas verticales)
- [ ] Referencias en formato APA (autor, año, título en itálicas)
- [ ] Números de página en pie de página
- [ ] Sin errores de sintaxis LaTeX

---

## Paquetes LaTeX esenciales (incluir SIEMPRE)

| Paquete | Propósito |
|---------|-----------|
| `inputenc[utf-8]` | Soporte caracteres UTF-8 (ñ, acentos) |
| `babel[spanish]` | Tipografía en español |
| `geometry[margin=2.54cm]` | Márgenes exactos |
| `setspace` | Control de espaciado (doble espacio) |
| `times` | Fuente Times New Roman |
| `booktabs` | Líneas elegantes en tablas |
| `graphicx` | Insertar gráficos/imágenes |
| `natbib` | Citaciones APA/Chicago |
| `hyperref` | Hipervínculos en PDF |
| `fancyhdr` | Encabezados/pies personalizados |
| `lastpage` | Referencia última página |

---

## Ejemplos de estructura APA en LaTeX

### Ejemplo 1: Apartado simple
```latex
\section{Introducción}
\justifying

Esta es la introducción del trabajo. Según \citet{Smith2020}, 
el tema es importante por...

\subsection{Contexto general}
El contexto se desarrolla aquí.
```

### Ejemplo 2: Tabla con notas APA
```latex
\begin{table}[h]
\centering
\caption{Estadísticos descriptivos de variables forestales.}
\label{tab:descriptivos}
\begin{tabular}{lcccc}
\toprule
\textbf{Variable} & \textbf{N} & \textbf{Media} & \textbf{DE} & \textbf{Rango} \\
\midrule
DAP (cm) & 150 & 28.4 & 6.2 & 15--45 \\
Altura (m) & 150 & 22.1 & 4.8 & 12--35 \\
Volumen (m³) & 150 & 0.65 & 0.28 & 0.15--1.80 \\
\bottomrule
\multicolumn{5}{l}{\small Nota. DAP = Diámetro a la altura del pecho; DE = Desviación estándar.} \\
\end{tabular}
\end{table}
```

### Ejemplo 3: Figura con caption
```latex
\begin{figure}[h]
\centering
\includegraphics[width=0.8\textwidth]{imagen.png}
\caption{Descripción de la figura en formato APA.}
\label{fig:etiqueta}
\end{figure}
```

---

## Checklist final para articulos científicos

Después de generar el código LaTeX:

1. **¿Se puede compilar?** — Verificar que no hay errores de sintaxis
2. **¿Márgenes correctos?** — 2.54 cm en todos lados (usar regla en PDF compilado)
3. **¿Espaciado doble?** — Verificar líneas entre párrafos
4. **¿Tablas elegantes?** — Sin líneas verticales, encabezados en negrita
5. **¿Normas APA?** — Referencias con autor, año, título, editorial
6. **¿Estructura completa?** — Portada → Resumen → Objetivos → Secciones → Conclusión → Referencias
7. **¿Palabras clave presentes?** — Después del resumen
8. **¿Números de página?** — En pie de página
9. **¿Sin viudas/huérfanas?** — Líneas aisladas al inicio/final de página

---

## Notas de implementación

- **Compilación recomendada**: `pdflatex archivo.tex` (2-3 pasadas para TOC y referencias)
- **Editor recomendado**: Overleaf, TexStudio, VSCode con LaTeX Workshop
- **Encoding**: Siempre UTF-8 en editor
- **Estructura de carpeta**: Poner imagen/gráficos en subcarpeta `/images`
- **Archivo .bib**: Crear por separado si hay >10 referencias

---

## Referencias de normas APA en LaTeX

Para más detalles sobre formato APA en LaTeX, consultar:
- `references/apa-citation-examples.md` — Ejemplos de citaciones
- `references/table-formatting.md` — Estilos de tablas elegantes
- `references/margin-verification.md` — Verificación de márgenes

Ver esos archivos cuando necesites detalles específicos.

---

## Flujo rápido (usuario apurado)

Si el usuario dice *"dame un artículo completo ya"*:

1. Preguntar MÍNIMO: título, autor, institución, tema
2. Generar estructura con contenido placeholder coherente
3. Marcar secciones como `[COMPLETAR: ...]`
4. Entregar código .tex compilable
5. Usuario rellena los placeholder

Esto es mejor que decir "no puedo sin información" — entregar algo funcional que pueda editar.

