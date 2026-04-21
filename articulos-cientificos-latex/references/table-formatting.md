# Tablas Elegantes en LaTeX - Formato APA

Guía completa para crear tablas profesionales, elegantes y conformes a estándares científicos sin exceso de líneas.

## Tabla de contenidos
1. Tabla básica APA (recomendada)
2. Tabla con alineación mixta
3. Tablas con datos estadísticos
4. Tabla con notas extensas
5. Tabla con encabezados multinivel
6. Erores comunes a evitar
7. Paquetes necesarios

---

## 1. Tabla Básica APA (Recomendada)

Esta es la estructura que debes usar para TODAS las tablas en artículos científicos:

**Código LaTeX:**
```latex
\begin{table}[h]
\centering
\caption{Título descriptivo de la tabla en formato APA.}
\label{tab:etiqueta_unica}
\begin{tabular}{lcc}
\toprule
\textbf{Encabezado 1} & \textbf{Encabezado 2} & \textbf{Encabezado 3} \\
\midrule
Dato A & 10.5 & 2.3 \\
Dato B & 20.1 & 4.7 \\
Dato C & 15.3 & 3.1 \\
\bottomrule
\end{tabular}
\end{table}
```

**Características:**
- `\toprule` — Línea superior gruesa
- `\midrule` — Línea divisoria bajo encabezados
- `\bottomrule` — Línea inferior gruesa
- Encabezados en `\textbf{}` (negrita)
- SIN líneas verticales (`|` | `|`)
- SIN líneas adicionales entre filas de datos
- Centered en la página

**Resultado visual:**
```
┌─────────────────────────────────────┐
│  Encabezado 1  │  Encabezado 2  │  │
├─────────────────────────────────────┤
│  Dato A    │  10.5    │  2.3    │
│  Dato B    │  20.1    │  4.7    │
│  Dato C    │  15.3    │  3.1    │
└─────────────────────────────────────┘
```

---

## 2. Tabla con Alineación Mixta

Alinear izquierda (`l`), centrado (`c`), derecha (`r`):

**Código LaTeX:**
```latex
\begin{table}[h]
\centering
\caption{Distribución de especies forestales por categoría diamétrica.}
\label{tab:distribucion}
\begin{tabular}{lrrc}
\toprule
\textbf{Especie} & \textbf{DAP (cm)} & \textbf{Frecuencia} & \textbf{\% Total} \\
\midrule
Teca (*Tectona grandis*) & 25--35 & 45 & 28.1 \\
Melina (*Gmelina arborea*) & 30--40 & 32 & 19.9 \\
Laurel (*Cordia alliodora*) & 20--30 & 58 & 36.1 \\
Guachipelín (*Diphysa robinioides*) & 15--25 & 25 & 15.6 \\
\bottomrule
\multicolumn{4}{l}{\small Nota. DAP = Diámetro a la altura del pecho.} \\
\end{tabular}
\end{table}
```

**Alineaciones:**
- `l` = Izquierda (texto largo)
- `c` = Centro (números pequeños)
- `r` = Derecha (números para alinear decimales)

---

## 3. Tabla con Datos Estadísticos

Formato típico para medias, desviaciones estándar y rangos:

**Código LaTeX:**
```latex
\begin{table}[h]
\centering
\caption{Estadísticos descriptivos de variables dendrométricas.}
\label{tab:descriptivos}
\begin{tabular}{lccccc}
\toprule
\textbf{Variable} & \textbf{N} & \textbf{Media} & \textbf{DE} & \textbf{Mín} & \textbf{Máx} \\
\midrule
DAP (cm) & 150 & 28.4 & 6.2 & 15.0 & 45.2 \\
Altura (m) & 150 & 22.1 & 4.8 & 12.3 & 35.6 \\
Volumen (m³) & 150 & 0.654 & 0.282 & 0.148 & 1.802 \\
Carbono (Mg) & 150 & 0.327 & 0.141 & 0.074 & 0.901 \\
\bottomrule
\multicolumn{6}{l}{\small Nota. N = número de observaciones; DE = desviación estándar;} \\
\multicolumn{6}{l}{\small Mín = valor mínimo; Máx = valor máximo.} \\
\end{tabular}
\end{table}
```

**Características clave:**
- Media ± DE en una sola columna O en columnas separadas
- Decimales alineados (usar `\phantom{0}` si es necesario)
- Nota explicativa al pie con abreviaturas
- Valores mínimos y máximos para contexto

---

## 4. Tabla con Notas Extensas

Para cuando necesitas explicar abreviaturas o proporcionar contexto:

**Código LaTeX:**
```latex
\begin{table}[h]
\centering
\caption{Ecuaciones alométricas para estimación de biomasa aérea.}
\label{tab:ecuaciones}
\begin{tabular}{lll}
\toprule
\textbf{Especie} & \textbf{Ecuación} & \textbf{$R^2$} \\
\midrule
Teca & $\log(Biomasa) = -1.532 + 2.414 \log(DAP)$ & 0.94 \\
Melina & $\log(Biomasa) = -1.289 + 2.325 \log(DAP)$ & 0.91 \\
Laurel & $\log(Biomasa) = -1.674 + 2.498 \log(DAP)$ & 0.93 \\
\bottomrule
\multicolumn{3}{l}{\small Nota. Ecuaciones tomadas de Chave et al. (2014).} \\
\multicolumn{3}{l}{\small Biomasa en kg de materia seca; DAP en cm; $R^2$ = coeficiente de determinación.} \\
\end{tabular}
\end{table}
```

**Para fórmulas matemáticas:**
- Usar `$...$` para modo matemático inline
- Usar `\log` para logaritmo natural
- Usar `\times` para multiplicación
- Usar potencias con `^{}`

---

## 5. Tabla con Encabezados Multinivel

Útil para tablas complejas con subgrupos:

**Código LaTeX:**
```latex
\begin{table}[h]
\centering
\caption{Crecimiento diamétrico anual por especie y ubicación.}
\label{tab:crecimiento}
\begin{tabular}{l@{\quad}cc@{\quad}cc}
\toprule
& \multicolumn{2}{c}{\textbf{Plantación A}} & \multicolumn{2}{c}{\textbf{Plantación B}} \\
\cmidrule(lr){2-3} \cmidrule(lr){4-5}
\textbf{Especie} & \textbf{Media} & \textbf{DE} & \textbf{Media} & \textbf{DE} \\
\midrule
Teca & 0.85 & 0.12 & 0.92 & 0.15 \\
Melina & 0.95 & 0.14 & 1.01 & 0.18 \\
Laurel & 0.72 & 0.10 & 0.78 & 0.12 \\
\bottomrule
\multicolumn{5}{l}{\small Nota. Media y DE = Media y desviación estándar del crecimiento (cm/año).} \\
\end{tabular}
\end{table}
```

**Comandos clave:**
- `\multicolumn{cols}{align}{contenido}` — Fusionar columnas
- `\cmidrule(lr){col1-col2}` — Línea parcial bajo encabezados
- `@{\quad}` — Espaciado entre grupos de columnas

---

## 6. Errores Comunes a Evitar

### ❌ ERROR: Líneas verticales

```latex
\begin{tabular}{|l|c|c|}  % ❌ NUNCA usar | | |
\hline
```

### ✅ CORRECTO: Sin líneas verticales

```latex
\begin{tabular}{lcc}      % ✅ Correcto
\toprule
```

---

### ❌ ERROR: Tabla se sale de márgenes

```latex
\begin{tabular}{llllllllll}  % ❌ Demasiadas columnas
```

**Solución:**
```latex
\begin{table}[h]
\centering
\resizebox{\textwidth}{!}{   % Ajustar ancho de tabla
\begin{tabular}{lcccc}
...
\end{tabular}}
\end{table}
```

O reducir tamaño de fuente:
```latex
\small
\begin{tabular}{...}
...
\end{tabular}
```

---

### ❌ ERROR: Demasiados espacios en blanco

```latex
\begin{tabular}{lcc}
\toprule
Data 1 & 10 & 20 \\
       &    &    \\  % ❌ Línea en blanco innecesaria
Data 2 & 15 & 25 \\
```

**Correcto:** SIN líneas en blanco dentro de la tabla.

---

### ❌ ERROR: Decimales desalineados

```latex
Valor A & 10.5 \\      % ❌ Posiciones diferentes
Valor B & 125.35 \\
```

**Solución 1: Usar alineación derecha (`r`)**
```latex
\begin{tabular}{lr}
Valor A & 10.5 \\       % ✅ Alineados a derecha
Valor B & 125.35 \\
```

**Solución 2: Usar decimales consistentes**
```latex
Valor A & 10.50 \\      % ✅ Mismo número de decimales
Valor B & 125.35 \\
```

---

## 7. Paquetes Necesarios

**En preámbulo LaTeX SIEMPRE incluir:**

```latex
\usepackage{booktabs}      % Para \toprule, \midrule, \bottomrule
\usepackage{array}         % Para alineación avanzada
\usepackage{multirow}      % Para fusionar filas (si aplica)
\usepackage{makecell}      % Para celdas con saltos de línea
```

**Ejemplo de preámbulo completo:**
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf-8]{inputenc}
\usepackage[spanish]{babel}
\usepackage[margin=2.54cm]{geometry}
\usepackage{booktabs}
\usepackage{array}
\usepackage{graphicx}
\usepackage{amsmath}

\begin{document}
...
\end{document}
```

---

## Checklist para tablas APA

Antes de compilar, verificar:

- [ ] Encabezados en negrita (`\textbf{}`)
- [ ] SIN líneas verticales
- [ ] `\toprule`, `\midrule`, `\bottomrule` presentes
- [ ] Caption descriptivo (no "Tabla 1" solo)
- [ ] Label único (`\label{tab:etiqueta}`)
- [ ] Notas explicativas en pie de tabla
- [ ] Tabla centrada (`\centering`)
- [ ] NO se sale de márgenes
- [ ] Decimales alineados
- [ ] Tamaño de fuente legible

---

## Ejemplo completo listo para usar

```latex
\begin{table}[h!]
\centering
\caption{Parámetros forestales de plantaciones de teca por edad.}
\label{tab:parametros_teca}
\begin{tabular}{lcccc}
\toprule
\textbf{Edad (años)} & \textbf{DAP (cm)} & \textbf{Altura (m)} & \textbf{Volumen (m³/ha)} & \textbf{IMA (m³/ha/año)} \\
\midrule
3 & 8.2 & 10.5 & 12.4 & 4.1 \\
5 & 14.3 & 17.2 & 45.8 & 9.2 \\
7 & 19.7 & 22.8 & 98.5 & 14.1 \\
10 & 26.4 & 28.1 & 185.2 & 18.5 \\
15 & 34.1 & 32.3 & 325.6 & 21.7 \\
\bottomrule
\multicolumn{5}{l}{\small Nota. DAP = Diámetro a la altura del pecho; IMA = Incremento medio anual.} \\
\multicolumn{5}{l}{\small Datos compilados de parcelas permanentes en Costa Rica (2010--2023).} \\
\end{tabular}
\end{table}
```

Este código genera una tabla profesional, elegante y completamente conforme a normas APA.

