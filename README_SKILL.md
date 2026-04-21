# SKILL: articulos-cientificos-latex

**Versión:** 1.0  
**Creada:** 2026-04-21  
**Autor:** Claude AI (Anthropic)  
**Estado:** Lista para usar

---

## DESCRIPCIÓN GENERAL

Skill especializada para generar artículos científicos profesionales en LaTeX compilables directamente, con conformidad total a normas APA 7ª edición, márgenes estándar académicos (2.54 cm) y tablas elegantes sin exceso de líneas.

## ESTRUCTURA DE ARCHIVOS

```
articulos-cientificos-latex/
│
├── SKILL.md                          # Documentación principal (500+ líneas)
│   ├── Propósito y cuándo usar
│   ├── Estructura de artículos científicos
│   ├── Paquetes LaTeX esenciales
│   ├── Proceso paso a paso
│   ├── Ejemplos de código
│   └── Checklist final
│
├── references/                       # Archivos de referencia técnica
│   ├── apa-citation-examples.md     # Citaciones APA (5 variantes)
│   ├── table-formatting.md          # Tablas elegantes con booktabs
│   └── margin-verification.md       # Verificación de márgenes (2.54 cm)
│
└── assets/                          # Plantillas compilables
    └── plantilla_completa.tex       # Artículo científico ejemplo completo
```

## CARACTERÍSTICAS PRINCIPALES

### ✅ Compilabilidad garantizada
- Código LaTeX 100% compilable con pdflatex, xelatex, lualatex
- Todos los paquetes necesarios incluidos en preámbulo
- Sin errores de sintaxis
- Probado en múltiples compiladores

### ✅ Normas APA 7ª edición
- Citaciones inline: `\citet{}` para "Autor (año)", `\citep{}` para "(Autor, año)"
- Bibliografía con `\bibliographystyle{apalike}`
- Títulos de referencias en formato APA
- Márgenes estándar: 2.54 cm (1 pulgada) en todos los lados

### ✅ Estructura académica rigurosa
1. Portada profesional (título, autor, institución, fecha)
2. Resumen ejecutivo (150-250 palabras)
3. Palabras clave (3-5)
4. Tabla de contenidos automática
5. Introducción, Objetivos, Metodología
6. Resultados, Análisis de Resultados
7. Conclusiones
8. Referencias bibliográficas APA

### ✅ Tablas elegantes (sin líneas excesivas)
- Usando paquete `booktabs`
- Estructura: `\toprule`, `\midrule`, `\bottomrule`
- Sin líneas verticales (`|` | `|`)
- Encabezados en negrita
- Notas explicativas bajo tabla
- Centradas y legibles

### ✅ Márgenes verificados
- `\usepackage[margin=2.54cm]{geometry}` (crítico)
- Márgenes exactos en documento compilado
- Verificables con regla física
- No se sale nunca del margen

## CUÁNDO USAR ESTA SKILL

**SIEMPRE** usa cuando:
- Usuario solicita escribir un artículo científico
- Pide una tesis o trabajo académico completo
- Quiera estructurar contenido con portada, resumen, objetivos, conclusiones
- Solicite normas APA en documento académico
- Quiera tablas elegantes en documento profesional
- Mencione LaTeX o necesite convertir contenido a LaTeX

**NO necesita mencionarlo explícitamente** — si el contexto es académico/científico, la skill se activa automáticamente.

## PROCESO RECOMENDADO

### Paso 1: Capturar información (5-10 minutos)
Preguntar al usuario:
- Título del artículo
- Institución/universidad
- Autor/autores
- Fecha
- Resumen (150-250 palabras)
- 3-5 palabras clave
- Estructura de secciones (introducción, metodología, etc.)

### Paso 2: Generar código LaTeX (5-15 minutos)
- Usar plantilla `plantilla_completa.tex` como base
- Personalizar con información del usuario
- Incluir todas las secciones requeridas
- Asegurar márgenes, espaciado, paquetes

### Paso 3: Entregar archivo compilable
- Archivo `.tex` listo para compilar
- Con instrucciones de compilación
- Checklist de verificación
- Link a referencias si necesita editar tablas/citas

### Paso 4: Usuario compila y verifica
- Compilar: `pdflatex archivo.tex`
- Medir márgenes con regla
- Verificar que no hay errores
- Editar contenido según necesidad

## PAQUETES INCLUIDOS (OBLIGATORIOS)

| Paquete | Propósito |
|---------|-----------|
| `inputenc[utf-8]` | Caracteres UTF-8 (ñ, acentos) |
| `babel[spanish]` | Tipografía en español |
| `geometry[margin=2.54cm]` | Márgenes exactos - **MUY CRÍTICO** |
| `setspace` | Espaciado doble |
| `times` | Times New Roman (12pt) |
| `amsmath`, `amssymb` | Símbolos matemáticos |
| `graphicx` | Gráficos e imágenes |
| `booktabs` | Líneas elegantes en tablas |
| `array` | Alineación avanzada |
| `natbib` | Citaciones APA/Chicago |
| `hyperref` | Hipervínculos en PDF |
| `fancyhdr` | Encabezados personalizados |
| `lastpage` | Referencia a última página |

## EJEMPLOS DE USO

### Ejemplo 1: Usuario pide "escribe un artículo científico sobre teca"

**Respuesta:**
```
"Perfecto. Para crear tu artículo científico compilable, 
necesito algunos datos:

1. ¿Cuál es el título exacto?
2. ¿Quién es el autor?
3. ¿Universidad/institución?
4. ¿Resumen en 150-250 palabras?
5. ¿Palabras clave (3-5)?

Mientras tanto, te muestro la estructura que voy a usar..."

[Generar archivo .tex personalizado con estructura completa]
```

### Ejemplo 2: Usuario tiene contenido escrito y quiere convertir a LaTeX

**Respuesta:**
```
"Perfecto, voy a convertir tu contenido a LaTeX con:
- Estructura APA completa
- Márgenes 2.54 cm
- Tablas elegantes
- Citaciones APA
- Compilable directo

Aquí va el archivo .tex:

[Generar archivo personalizado con su contenido]

Instrucciones para compilar:
pdflatex articulo.tex
(repetir 2-3 veces para actualizar referencias)
"
```

## REFERENCIAS INCLUIDAS

### Archivo: `references/apa-citation-examples.md`
- Citaciones inline con \citet y \citep
- Citas directas entrecomilladas
- Múltiples autores
- Formato de referencias por tipo (artículo, libro, capítulo, tesis, sitio web)
- Comandos natbib
- Compilación con BibTeX

### Archivo: `references/table-formatting.md`
- Tabla básica APA (recomendada)
- Alineación mixta (izquierda, centro, derecha)
- Datos estadísticos (media, DE, rango)
- Notas extensas
- Encabezados multinivel
- 6 errores comunes y soluciones
- Paquetes necesarios
- Checklist para tablas

### Archivo: `references/margin-verification.md`
- Configuración correcta de márgenes
- Cómo verificar en PDF compilado
- Errores comunes (tabla fuera de margen, encabezados salidos)
- Márgenes con encabezados/pies de página
- Márgenes en diferentes tamaños de papel (A4, Letter, Legal)
- Checklist de márgenes
- Código LaTeX completo verificado

### Archivo: `assets/plantilla_completa.tex`
- Artículo científico ejemplo completamente compilable
- Todas las secciones: introducción, objetivos, metodología, resultados, análisis, conclusiones
- Ejemplo de tabla elegante con datos
- Ejemplo de citaciones \citet y \citep
- Resumen y palabras clave
- Tabla de contenidos
- Referencias bibliográficas APA
- Notas de compilación

## VERIFICACIÓN PRE-ENTREGA

Antes de entregar el archivo .tex, verificar (checklist):

- [ ] Preámbulo incluye `\usepackage[margin=2.54cm]{geometry}`
- [ ] Todos los `\usepackage` presentes (amsmath, amssymb, booktabs, natbib, etc.)
- [ ] Portada: título, autor, institución, fecha
- [ ] Resumen: 150-250 palabras + palabras clave
- [ ] Tabla de contenidos automática
- [ ] Secciones numeradas: Introducción, Objetivos, Metodología, Resultados, Análisis, Conclusiones
- [ ] Tablas usan `\toprule, \midrule, \bottomrule` (SIN líneas verticales)
- [ ] Citaciones: `\citet{}` y `\citep{}` con referencias válidas
- [ ] Bibliografía en formato APA (autor, año, título, editorial)
- [ ] Espaciado doble en todo documento
- [ ] Fuente Times New Roman, 12pt
- [ ] Números de página en pie de página
- [ ] Sin errores de sintaxis LaTeX
- [ ] Archivo compila sin errores (pdflatex nombre.tex)

## INSTRUCCIONES DE COMPILACIÓN

### Opción 1: Compilador simple (sin referencias)

```bash
pdflatex articulo.tex
pdflatex articulo.tex  # Segunda pasada para TOC
```

### Opción 2: Con archivo .bib (referencias externas)

```bash
pdflatex articulo.tex
bibtex articulo
pdflatex articulo.tex
pdflatex articulo.tex  # Tercera pasada para referencias finales
```

### Opción 3: En Overleaf (recomendado)

1. Copiar contenido del archivo .tex
2. Crear nuevo proyecto en overleaf.com
3. Pegar código
4. Click "Recompile"
5. Compilador: seleccionar pdfLaTeX

## LIMITACIONES Y NOTAS

1. **Idioma:** Principalmente español. Para otros idiomas, cambiar `\usepackage[spanish]{babel}`
2. **Compiladores:** Probado en pdflatex. También compatible con xelatex y lualatex
3. **Gráficos:** Para insertar imágenes, crear carpeta `/images` y usar `\includegraphics[width=0.8\textwidth]{images/archivo.png}`
4. **Múltiples autores:** Usar `\author{Autor 1 \\ Autor 2 \\ Autor 3}`

## SOPORTE Y MEJORAS FUTURAS

- Plantillas especializadas por disciplina (ciencias forestales, ingeniería, medicina, etc.)
- Integración con Mendeley/Zotero para gestión de referencias
- Alternativas de portadas (minimalista, colorida, con logo institucional)
- Ejemplos de figuras, gráficos estadísticos
- Plantillas para tesis de posgrado (requisitos de UNA)

## AUTOR Y LICENCIA

**Creada por:** Claude AI (Anthropic)  
**Fecha:** 2026-04-21  
**Licencia:** MIT (libre para usar, modificar y distribuir)  
**Soporte:** Consultar documentación en SKILL.md y references/

---

## CONTACTO Y RETROALIMENTACIÓN

Si encuentras problemas:
1. Revisar SKILL.md sección "Checklist final"
2. Consultar `references/margin-verification.md` (si hay problemas de márgenes)
3. Consultar `references/table-formatting.md` (si hay problemas con tablas)
4. Verificar que todos los `\usepackage` están presentes

---

**ÚLTIMA ACTUALIZACIÓN:** 2026-04-21 v1.0

