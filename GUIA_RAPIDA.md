# GUÍA RÁPIDA - Skill Artículos Científicos en LaTeX

**Para usuarios que quieren empezar YA**

---

## 1. ¿QUÉ ES ESTA SKILL?

Es un conjunto de instrucciones para que Claude genere automáticamente artículos científicos completos en LaTeX que:
- Se compilan sin errores
- Cumplen normas APA 7ª edición
- Tienen márgenes exactos (2.54 cm)
- Incluyen tablas elegantes
- Están listos para enviar a revisor/profesor

---

## 2. CÓMO USAR (PASOS RÁPIDOS)

### Paso 1: Solicitar un artículo (5 minutos)

Decir a Claude:

```
"Quiero escribir un artículo científico sobre 
[tu tema] con estructura completa APA"
```

O:

```
"Tengo este contenido escrito. Quiero convertirlo 
a un artículo científico en LaTeX compilable"
```

### Paso 2: Proporcionar información (5 minutos)

Claude te pedirá:
- Título del artículo
- Tu nombre (autor)
- Institución
- Resumen (150-250 palabras)
- Palabras clave (3-5)

**Si no tienes todo:** No importa, Claude puede generar placeholders que editas después.

### Paso 3: Claude genera el código (5-10 minutos)

Recibirás un archivo `.tex` que puedes:
- Descargar
- Abrir en Overleaf (recomendado)
- Compilar en tu computadora

### Paso 4: Compilar (2 minutos)

**Opción A: En Overleaf (más fácil)**
- Ir a overleaf.com
- Crear proyecto nuevo
- Copiar/pegar el código .tex
- Click "Recompile"
- Listo

**Opción B: En tu PC**
```bash
pdflatex nombre_articulo.tex
```
(Repetir comando 2-3 veces para actualizar referencias)

---

## 3. ESTRUCTURA DEL ARTÍCULO (QUÉ INCLUYE)

```
Portada
  ↓
Resumen (250 palabras)
  ↓
Palabras clave
  ↓
Tabla de contenidos
  ↓
1. Introducción
2. Objetivos (si aplica)
3. Metodología
4. Resultados
5. Análisis de Resultados
6. Conclusiones
  ↓
Referencias (APA)
```

---

## 4. CARACTERÍSTICAS PRINCIPALES

### ✅ Márgenes = 2.54 cm exactos

Verificable con regla física. No se sale nunca.

### ✅ Citaciones APA automáticas

Usa:
- `\citet{Autor2020}` → Autor (2020)
- `\citep{Autor2020}` → (Autor, 2020)

### ✅ Tablas elegantes

Sin líneas feas. Ejemplo:

```
┌──────────────────────────────┐
│ Variable     │  Media  │ DE  │
├──────────────────────────────┤
│ DAP (cm)     │  28.4   │6.2  │
│ Altura (m)   │  22.1   │4.8  │
└──────────────────────────────┘
```

### ✅ 100% compilable

Código sin errores. Probado.

---

## 5. EJEMPLO MÍNIMO (COPIAR Y PEGAR)

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf-8]{inputenc}
\usepackage[spanish]{babel}
\usepackage[margin=2.54cm]{geometry}
\usepackage{setspace}
\doublespacing
\usepackage{times}
\usepackage{booktabs}
\usepackage{natbib}

\title{Mi Artículo Científico}
\author{Mi Nombre \\ Mi Institución}
\date{\today}

\begin{document}

\maketitle

\begin{abstract}
Este es mi resumen (150-250 palabras).
\end{abstract}

\section{Introducción}
Introducción aquí.

\section{Metodología}
Métodos aquí.

\section{Resultados}
Hallazgos aquí.

\section{Conclusiones}
Conclusiones aquí.

\begin{thebibliography}{99}
\bibitem{Smith2020} Smith, J. (2020). Título. Editorial.
\end{thebibliography}

\end{document}
```

Copiar → Pegar en Overleaf → Compilar → Listo.

---

## 6. CHECKLIST FINAL (ANTES DE ENVIAR)

- [ ] ¿Se compiló sin errores?
- [ ] ¿Mides márgenes con regla? (deben ser 2.54 cm)
- [ ] ¿Tiene portada, resumen, secciones, referencias?
- [ ] ¿Las tablas se ven bien?
- [ ] ¿Pusiste tu nombre como autor?
- [ ] ¿Verificaste que tu institución está correcta?

Si sí a todo → Listo para enviar.

---

## 7. PROBLEMAS COMUNES Y SOLUCIONES

### Problema: "Error al compilar"

**Solución:** 
- Verificar que copiaste TODO el código
- No dejar líneas cortadas
- Copiar del inicio `\documentclass` al final `\end{document}`

### Problema: "Tabla se sale del margen"

**Solución:**
- Reducir número de columnas
- O usar `\resizebox{\textwidth}{!}{...}`

### Problema: "No veo números de página"

**Solución:**
- Agregar en preámbulo:
```latex
\usepackage{fancyhdr}
\pagestyle{fancy}
\rfoot{\thepage}
```

### Problema: "Márgenes no son exactos"

**Solución:**
- Verificar que preámbulo tiene:
```latex
\usepackage[margin=2.54cm]{geometry}
```
- NO cambiar `2.54cm`

---

## 8. ARCHIVOS INCLUIDOS EN LA SKILL

| Archivo | Para qué |
|---------|----------|
| `SKILL.md` | Documentación completa (500+ líneas) |
| `plantilla_completa.tex` | Ejemplo compilable listo para usar |
| `apa-citation-examples.md` | Cómo citar referencias APA |
| `table-formatting.md` | Cómo hacer tablas elegantes |
| `margin-verification.md` | Cómo verificar márgenes exactos |

---

## 9. COMPILADORES RECOMENDADOS

### Online (más fácil)
**Overleaf** — overleaf.com
- Sin instalar nada
- Colaborativo
- Interfaz visual

### Descargar e instalar
- **MiKTeX** (Windows) — miktex.org
- **MacTeX** (Mac) — tug.org/mactex
- **TeX Live** (Linux) — tug.org/texlive

---

## 10. PREGUNTAS FRECUENTES

### ¿Puedo editar después de generar?

**Sí.** El archivo .tex es texto. Edita en cualquier editor (Overleaf, Word, Notepad, etc.)

### ¿Debo saber programar?

**No.** LaTeX se ve complejo pero Claude genera todo. Solo edita el contenido.

### ¿Funciona en Mac/Windows/Linux?

**Sí.** LaTeX es universal. Overleaf funciona en cualquier navegador.

### ¿Qué pasa si tengo gráficos/imágenes?

Usar:
```latex
\includegraphics[width=0.8\textwidth]{imagen.png}
```

### ¿Puedo tener múltiples autores?

**Sí:**
```latex
\author{Autor 1 \\ Autor 2 \\ Autor 3}
```

### ¿APA 7ª es lo más reciente?

**Sí.** APA 7ª es la versión actual (2020).

---

## 11. FLUJO EN 3 MINUTOS

```
TÚ: "Quiero un artículo científico sobre teca"
        ↓
CLAUDE: "Dame título, autor, institución, resumen"
        ↓
TÚ: [proporcionas información]
        ↓
CLAUDE: [genera archivo .tex compilable]
        ↓
TÚ: Descargas → Abres en Overleaf → Compilas
        ↓
RESULTADO: PDF con estructura APA completa, márgenes exactos,
           tablas elegantes, listo para enviar
```

---

## 12. CONTACTO Y AYUDA

Si tienes dudas:

1. Consulta `SKILL.md` (documentación completa)
2. Revisa `references/` para detalles técnicos
3. Copia-pega ejemplo de `plantilla_completa.tex`
4. Pide ayuda a Claude: "¿Cómo hago [X cosa] en LaTeX?"

---

**Hecho fácil. Hecho bien. Listo para compilar.**

Para más detalles, ver `README_SKILL.md` o documentación completa en `SKILL.md`.

