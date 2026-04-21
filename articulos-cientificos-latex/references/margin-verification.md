# Verificación de Márgenes en LaTeX - Estándar Académico

Guía para asegurar que los márgenes sean exactos (2.54 cm / 1 pulgada) en todos los lados según normas académicas y APA.

## Tabla de contenidos
1. Configuración correcta de márgenes en LaTeX
2. Cómo verificar márgenes en PDF compilado
3. Errores comunes de márgenes
4. Márgenes con encabezados/pies de página
5. Márgenes en diferentes tamaños de papel

---

## 1. Configuración Correcta de Márgenes

### Opción 1: Usando `geometry` (RECOMENDADO)

**Código LaTeX:**
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[margin=2.54cm]{geometry}
```

Esto establece **2.54 cm en los cuatro lados** (arriba, abajo, izquierda, derecha).

### Opción 2: Márgenes asimétricos (si necesario)

```latex
\usepackage[left=2.54cm, right=2.54cm, top=2.54cm, bottom=2.54cm]{geometry}
```

O en pulgadas (equivalente):
```latex
\usepackage[margin=1in]{geometry}
```

### Opción 3: Con encabezados y pies (para documentos con páginas numeradas)

```latex
\usepackage[margin=2.54cm, headheight=15pt, headsep=0.5cm, footskip=0.5cm]{geometry}
```

Esto asegura que:
- Encabezados respeten el margen superior
- Pies de página respeten el margen inferior
- NO se superpongan sobre el margen

---

## 2. Cómo Verificar Márgenes en PDF Compilado

### Método 1: Regla física (más preciso)

1. Imprimir página en papel A4
2. Colocar regla sobre papel
3. Medir desde borde de papel a inicio de texto en cada lado
4. Debe ser exactamente 2.54 cm (1 pulgada)

### Método 2: Visor de PDF (Acrobat Reader)

1. Abrir PDF compilado en Adobe Acrobat Reader
2. Ir a **View → Show/Hide → Rulers & Grids → Rulers**
3. Verificar que primera línea de texto está a 2.54 cm del borde
4. Hacer esto en todos los lados

### Método 3: Propiedades del documento (LaTeX)

En el archivo `.log` de compilación, verificar:
```
geometry detected driver: pdftex
... page width: 210.0mm
... page height: 297.0mm
... left margin: 25.4mm      ← Debe ser 25.4 mm
... top margin: 25.4mm
... right margin: 25.4mm
... bottom margin: 25.4mm
```

---

## 3. Errores Comunes de Márgenes

### ❌ ERROR: Márgenes incorrectos por defecto

**Código erróneo:**
```latex
\documentclass[12pt]{article}
% Sin \usepackage[margin=2.54cm]{geometry}
```

**Problema:** LaTeX usa márgenes por defecto (~1 pulgada izquierda/derecha, variable arriba/abajo)

**Solución:**
```latex
\usepackage[margin=2.54cm]{geometry}
```

---

### ❌ ERROR: Tabla o figura se sale del margen

**Problema común:** Tabla muy ancha causa overflow

**Código erróneo:**
```latex
\begin{table}[h]
\begin{tabular}{llllllllll}  % 9 columnas → demasiado ancho
...
\end{tabular}
\end{table}
```

**Soluciones:**

**Opción 1: Reducir escala**
```latex
\begin{table}[h]
\centering
\resizebox{0.9\textwidth}{!}{
\begin{tabular}{llllllllll}
...
\end{tabular}}
\end{table}
```

**Opción 2: Rotar tabla (landscape)**
```latex
\usepackage{rotating}
...
\begin{sidewaystable}
\centering
\begin{tabular}{llllllllll}
...
\end{tabular}
\end{sidewaystable}
```

**Opción 3: Reducir fuente en tabla**
```latex
\begin{table}[h]
\centering
\small  % o \footnotesize
\begin{tabular}{llllllllll}
...
\end{tabular}
\end{table}
```

---

### ❌ ERROR: Encabezados/pies se salen del margen

**Problema:** Numeración de página o encabezados demasiado altos/bajos

**Código erróneo:**
```latex
\usepackage[margin=2.54cm]{geometry}
% Sin configurar headsep, footskip
\usepackage{fancyhdr}
\pagestyle{fancy}
\lhead{Título}
\rfoot{Página \thepage}
```

**Solución:**
```latex
\usepackage[
  margin=2.54cm,
  headheight=15pt,      % Altura del encabezado
  headsep=0.8cm,        % Distancia encabezado a texto
  footskip=1.0cm        % Distancia texto a pie
]{geometry}

\usepackage{fancyhdr}
\pagestyle{fancy}
\lhead{\small Título}   % Fuente pequeña en encabezado
\rfoot{\small Página \thepage}
```

---

### ❌ ERROR: Márgenes diferentes en primera página

**Problema:** Primera página (portada) tiene márgenes distintos

**Solución (si es necesario):**
```latex
\newgeometry{margin=2.54cm}  % Para páginas regulares
% Portada aquí
\restoregeometry            % Restablecer márgenes

\titlepage
...
\end{titlepage}

\newgeometry{margin=2.54cm}  % Volver a márgenes normales
```

Pero para artículos científicos, **recomendamos márgenes consistentes en todo el documento**.

---

## 4. Márgenes con Encabezados y Pies de Página

### Configuración completa recomendada

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[
  margin=2.54cm,
  headheight=15pt,
  headsep=0.7cm,
  footskip=0.7cm
]{geometry}

\usepackage{fancyhdr}
\pagestyle{fancy}

\lhead{\small \textit{Apellido del autor}}
\chead{}
\rhead{\small Página \thepage}

\lfoot{}
\cfoot{}
\rfoot{}

\renewcommand{\headrulewidth}{0.5pt}  % Línea bajo encabezado
\renewcommand{\footrulewidth}{0pt}    % Sin línea sobre pie
```

**Características:**
- Encabezado con nombre del autor y número de página (APA)
- Márgenes respetados en encabezado y pie
- Línea divisoria bajo encabezado (opcional)

---

## 5. Márgenes en Diferentes Tamaños de Papel

### Papel A4 (estándar universal)

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[margin=2.54cm]{geometry}
```

**Dimensiones:**
- Ancho: 210 mm
- Alto: 297 mm
- Márgenes: 25.4 mm (1 pulgada) en todos lados
- Área de texto: 159.2 mm × 246.2 mm

### Papel Letter (8.5" × 11" - América del Norte)

```latex
\documentclass[12pt,letterpaper]{article}
\usepackage[margin=2.54cm]{geometry}
```

**Nota:** 2.54 cm = 1 pulgada, así que esto es equivalente a márgenes de 1 pulgada estándar estadounidense.

### Papel Legal (8.5" × 14")

```latex
\documentclass[12pt,legalpaper]{article}
\usepackage[margin=2.54cm]{geometry}
```

---

## 6. Checklist de Márgenes

Antes de entregar documento:

- [ ] `\usepackage[margin=2.54cm]{geometry}` en preámbulo
- [ ] Medir con regla física: 2.54 cm en los 4 lados
- [ ] Sin tablas fuera de margen
- [ ] Sin figuras fuera de margen
- [ ] Encabezados dentro de márgenes
- [ ] Pies de página dentro de márgenes
- [ ] Numeración de página visible y dentro de márgenes
- [ ] Primera página tiene mismos márgenes
- [ ] Última página tiene mismos márgenes
- [ ] Log de compilación sin errores de geometry

---

## 7. Código LaTeX Completo (plantilla con márgenes verificados)

```latex
\documentclass[12pt,a4paper]{article}

% ========== GEOMETRÍA Y MÁRGENES ==========
\usepackage[
  margin=2.54cm,
  headheight=15pt,
  headsep=0.7cm,
  footskip=0.7cm
]{geometry}

% ========== PAQUETES BÁSICOS ==========
\usepackage[utf-8]{inputenc}
\usepackage[spanish]{babel}
\usepackage{setspace}
\usepackage{times}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{array}
\usepackage{hyperref}
\usepackage{natbib}
\usepackage{fancyhdr}
\usepackage{lastpage}
\usepackage{ragged2e}

% ========== CONFIGURACIÓN ESPACIADO ==========
\onehalfspacing  % o \doublespacing

% ========== ENCABEZADOS Y PIES ==========
\pagestyle{fancy}
\lhead{\small \textit{Apellido et al.}}
\chead{}
\rhead{\small Página \thepage\ de \pageref{LastPage}}

\lfoot{}
\cfoot{}
\rfoot{}

\renewcommand{\headrulewidth}{0.5pt}
\renewcommand{\footrulewidth}{0pt}

% ========== DOCUMENTO ==========
\title{Título del Artículo Científico}
\author{Nombre del Autor}
\date{\today}

\begin{document}

\maketitle

\begin{abstract}
Resumen aquí (máx 250 palabras).
\end{abstract}

\section{Introducción}
Contenido...

% ... más secciones ...

\bibliographystyle{apalike}
\bibliography{referencias}

\end{document}
```

Este código garantiza márgenes correctos y compilación sin problemas.

---

## Verificación final

Para asegurar márgenes correctos en tu documento:

1. **Compilar**: `pdflatex archivo.tex`
2. **Revisar log**: Buscar `margin` en archivo `.log`
3. **Imprimir**: Una página, medir con regla
4. **Si hay error**: Verificar que `\usepackage[margin=2.54cm]{geometry}` está en preámbulo SIN comentarios

Si todos los márgenes miden exactamente 2.54 cm (1 pulgada), **cumple normas APA**.

