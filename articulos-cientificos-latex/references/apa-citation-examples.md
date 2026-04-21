# Ejemplos de Citaciones APA en LaTeX

Esta referencia proporciona ejemplos de cómo citar correctamente en formato APA 7ª edición dentro de código LaTeX.

## Tabla de contenidos
1. Citaciones inline
2. Citaciones al final de oración
3. Citas directas (entrecomilladas)
4. Múltiples autores
5. Formato de referencias en bibliografía

---

## 1. Citaciones Inline

### Un autor

**LaTeX:**
```latex
\citet{Smith2020} argumenta que...
```

**Resultado en PDF:** Smith (2020) argumenta que...

**Con natbib:**
```latex
\cite{Smith2020}  % (Smith, 2020)
\citet{Smith2020} % Smith (2020)
\citep{Smith2020} % (Smith, 2020)
```

### Dos autores

**LaTeX:**
```latex
\citet{Smith2020} y \citet{Johnson2019} encontraron...
```

O en paréntesis:
```latex
Estudios recientes \citep{Smith2020, Johnson2019} demuestran...
```

**Resultado:** (Smith, 2020; Johnson, 2019)

### Tres o más autores (primera mención)

**LaTeX:**
```latex
\citet{Smith2020} et al. descubrieron...
```

**Resultado:** Smith et al. (2020) descubrieron...

---

## 2. Citaciones al Final de Oración

### Formato parentético

**LaTeX:**
```latex
La investigación confirma este hallazgo \citep{Smith2020}.
```

**Resultado:** La investigación confirma este hallazgo (Smith, 2020).

### Múltiples fuentes

**LaTeX:**
```latex
Varios estudios respaldan esta conclusión \citep{Smith2020, Johnson2019, Brown2021}.
```

**Resultado:** Varios estudios respaldan esta conclusión (Smith, 2020; Johnson, 2019; Brown, 2021).

---

## 3. Citas Directas (Entrecomilladas)

### Cita corta (menos de 40 palabras)

**LaTeX:**
```latex
Según \citet{Smith2020}, ``la metodología propuesta es superior 
en eficiencia'' (p. 45).
```

**Resultado:** Según Smith (2020), "la metodología propuesta es superior en eficiencia" (p. 45).

### Cita larga (40+ palabras - en bloque)

**LaTeX:**
```latex
\begin{quote}
\noindent
La investigación demuestra que las técnicas tradicionales presentan 
limitaciones significativas en contextos complejos. Aunque han sido 
ampliamente utilizadas, los nuevos enfoques ofrecen ventajas sustanciales 
en términos de precisión y eficiencia operativa. \citep[p. 78]{Smith2020}
\end{quote}
```

---

## 4. Múltiples Autores - Variantes

### Dos autores

**LaTeX en .bib:**
```bibtex
@article{Smith2020,
  author = {Smith, John and Johnson, Mary},
  year = {2020},
  title = {Título del artículo},
  journal = {Nombre Revista}
}
```

**En texto:**
```latex
\citet{Smith2020} demuestran...  % Smith y Johnson (2020)
\citep{Smith2020}                % (Smith y Johnson, 2020)
```

### Tres autores

**LaTeX en .bib:**
```bibtex
@article{Smith2020,
  author = {Smith, John and Johnson, Mary and Brown, Robert},
  year = {2020},
  title = {Título del artículo},
  journal = {Nombre Revista}
}
```

**Primera mención en texto:**
```latex
\citet{Smith2020} encontraron...  % Smith, Johnson, y Brown (2020)
```

**Menciones posteriores:**
```latex
\citet{Smith2020} también...      % Smith et al. (2020)
```

---

## 5. Formato de Referencias en Bibliografía APA

### Artículo de revista

**Formato APA:**
Smith, J., Johnson, M., & Brown, R. (2020). Título del artículo en minúsculas. *Nombre de la Revista Científica*, *volumen*(número), páginas. https://doi.org/10.xxxx/xxxxx

**LaTeX .bib:**
```bibtex
@article{Smith2020,
  author = {Smith, John and Johnson, Mary and Brown, Robert},
  year = {2020},
  title = {Título del artículo en minúsculas},
  journal = {Nombre de la Revista Científica},
  volume = {15},
  number = {3},
  pages = {123--145},
  doi = {10.xxxx/xxxxx}
}
```

### Libro

**Formato APA:**
Smith, J. (2019). *Título del libro en itálica*. Editorial. https://doi.org/10.xxxx/xxxxx

**LaTeX .bib:**
```bibtex
@book{Smith2019,
  author = {Smith, John},
  year = {2019},
  title = {Título del libro en itálica},
  publisher = {Editorial},
  doi = {10.xxxx/xxxxx}
}
```

### Capítulo de libro

**Formato APA:**
Johnson, M. (2018). Título del capítulo. En J. Smith (Ed.), *Título del libro* (pp. 50–75). Editorial.

**LaTeX .bib:**
```bibtex
@inbook{Johnson2018,
  author = {Johnson, Mary},
  year = {2018},
  title = {Título del capítulo},
  booktitle = {Título del libro},
  editor = {Smith, John},
  pages = {50--75},
  publisher = {Editorial}
}
```

### Tesis/Disertación

**Formato APA:**
Brown, R. (2017). *Título de la tesis*. [Tesis doctoral, Universidad de Costa Rica]. RepositorioUCR.

**LaTeX .bib:**
```bibtex
@phdthesis{Brown2017,
  author = {Brown, Robert},
  year = {2017},
  title = {Título de la tesis},
  school = {Universidad de Costa Rica},
  type = {Tesis doctoral}
}
```

### Sitio web

**Formato APA:**
García, L. (2021). Título de la página. Recuperado de https://www.ejemplo.com/articulo

**LaTeX .bib:**
```bibtex
@misc{Garcia2021,
  author = {García, Luis},
  year = {2021},
  title = {Título de la página},
  howpublished = {\url{https://www.ejemplo.com/articulo}},
  note = {Recuperado de}
}
```

---

## Buenas prácticas en LaTeX + APA

1. **Mantener archivo .bib limpio** — Una entrada por referencia, sin duplicados
2. **Usar \citet para autor en sujeto** — "Smith (2020) encontró..."
3. **Usar \citep para autor en objeto** — "Se encontró que... (Smith, 2020)"
4. **Números de página en citas directas** — SIEMPRE incluir con `(p. XX)` o `(pp. XX–YY)`
5. **Idioma de títulos** — En inglés si es artículo inglés, en español si es español
6. **Verificar estilo bibliográfico** — Usar `\bibliographystyle{apalike}` o `apacite`

---

## Comandos útiles natbib

```latex
\cite{key}           % (Autor, 2020)
\citet{key}          % Autor (2020)
\citep{key}          % (Autor, 2020)
\cite[p. 10]{key}    % (Autor, 2020, p. 10)
\citet[p. 10]{key}   % Autor (2020, p. 10)
\nocite{key}         % Cita no visible (solo en bibliografía)
\nocite{*}           % Incluir toda la .bib en referencias
```

---

## Compilación con BibTeX

Para que las referencias funcionen correctamente:

```bash
pdflatex archivo.tex    # Primera pasada
bibtex archivo          # Procesa referencias
pdflatex archivo.tex    # Segunda pasada (TOC)
pdflatex archivo.tex    # Tercera pasada (referencias finales)
```

O en Overleaf: activar "LaTeX Latency" y seleccionar BibTeX como motor.

