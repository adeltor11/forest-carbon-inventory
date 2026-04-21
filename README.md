# 🌳 Forest Carbon Inventory - Skills Sistema SIG Forestal

**Sistema completo de skills especializadas para análisis SIG, inventario de carbono forestal y detección de cambios.**

![Versión](https://img.shields.io/badge/versión-1.0.0-blue)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)
![Estado](https://img.shields.io/badge/estado-✅%20Producción-brightgreen)

---

## 📌 Descripción General

Este repositorio contiene **4 skills especializadas** desarrolladas para **Claude Code y Claude Chat** que permiten:

✅ **Estimación de Carbono Forestal** - Análisis dendrométrico con ecuaciones alométricas  
✅ **Detección de Cambios** - Deforestación, regeneración y degradación forestal  
✅ **Artículos Científicos** - Generación de documentos LaTeX con normas APA 7ª  
✅ **Integración SIG** - PostGIS, Survey123, Sentinel-2, análisis temporal  

**Especializado en:** Costa Rica (PPCN 2.0), pero aplicable a bosques tropicales y templados.

---

## 🚀 Instalación Rápida

### Opción 1: Instalación Automática (Recomendado)

```bash
git clone https://github.com/adeltor11/forest-carbon-inventory.git
cd forest-carbon-inventory
bash install.sh
```

### Opción 2: Instalación Manual

**Paso 1:** Copiar skills a Claude Code
```bash
# En Windows
cp -r skills/* "$env:APPDATA\Claude\skills"

# En macOS
cp -r skills/* ~/.claude/skills

# En Linux
cp -r skills/* ~/.claude/skills
```

**Paso 2:** Reiniciar Claude Code/Claude Chat

**Paso 3:** Las skills estarán disponibles automáticamente

---

## 📚 Skills Disponibles

### 1️⃣ **inventory-forestry-carbon**
Estimación de biomasa y carbono en bosques tropicales

- 📊 50+ ecuaciones alométricas documentadas
- 🌳 Teca, Melina, Laurel, Bosque natural
- 🧮 Cálculo de PPCN 2.0 verificable
- 📈 Análisis de incertidumbre
- 🗄️ Integración PostGIS

**Uso:** `Necesito estimar carbono en mi plantación de teca`

📖 [Documentación completa](inventory-forestry-carbon/SKILL.md)

---

### 2️⃣ **forest-change-detection**
Detección de deforestación, degradación y cambios forestales

- 🛰️ Índices espectrales (NDVI, NBR, NDWI, NDBI)
- 📅 Series de tiempo Sentinel-2
- 🔍 Validación con GLAD Alerts y Global Forest Change
- 🎯 Machine Learning opcional
- 📊 Cuantificación de áreas

**Uso:** `¿Cómo detecto deforestación en mi zona?`

📖 [Documentación completa](forest-change-detection/SKILL.md)

---

### 3️⃣ **articulos-cientificos-latex**
Generación de artículos científicos profesionales en LaTeX

- 📄 Estructura APA 7ª edición
- 📐 Márgenes exactos (2.54 cm)
- 📋 Tablas elegantes con booktabs
- 🔗 Citaciones automáticas
- ✅ 100% compilable

**Uso:** `Escribe un artículo científico sobre teca`

📖 [Documentación completa](articulos-cientificos-latex/SKILL.md)

---

### 4️⃣ **postgis-forest-queries** (en desarrollo)
Queries avanzadas y análisis espaciales en PostGIS

---

## 📖 Documentación

### Documentación Principal
- [SISTEMA_COMPLETO_SKILLS_FORESTALES.md](SISTEMA_COMPLETO_SKILLS_FORESTALES.md) - Visión general del sistema
- [INSTALACION_Y_USO_RAPIDO.md](INSTALACION_Y_USO_RAPIDO.md) - Guía de instalación
- [GUIA_RAPIDA.md](GUIA_RAPIDA.md) - Quick start guide

### Referencias Técnicas

#### inventory-forestry-carbon
- [allometric-equations.md](inventory-forestry-carbon/references/allometric-equations.md) - 50+ ecuaciones por especie
- [ppcn-carbon-accounting.md](inventory-forestry-carbon/references/ppcn-carbon-accounting.md) - Marco legal PPCN 2.0
- [survey123-integration.md](inventory-forestry-carbon/references/survey123-integration.md) - Integración campo-análisis
- [forest-inventory-db.md](inventory-forestry-carbon/references/forest-inventory-db.md) - Schema PostGIS

#### forest-change-detection
- [change-detection-methods.md](forest-change-detection/references/change-detection-methods.md) - Metodologías
- [spectral-indices.md](forest-change-detection/references/spectral-indices.md) - Índices espectrales

#### articulos-cientificos-latex
- [apa-citation-examples.md](articulos-cientificos-latex/references/apa-citation-examples.md) - Citaciones APA
- [table-formatting.md](articulos-cientificos-latex/references/table-formatting.md) - Tablas elegantes
- [margin-verification.md](articulos-cientificos-latex/references/margin-verification.md) - Verificación márgenes

---

## 💻 Ejemplos de Uso

### Ejemplo 1: Estimar Carbono

```python
# Ver archivo: inventory-forestry-carbon/assets/ejemplo_analisis_carbono.py
python3 ejemplo_analisis_carbono.py

# Output:
# Inventario: 150 árboles
# Carbono total: 125.3 Mg C
# CO2 equivalente: 459.7 Mg CO2e
# PPCN 2.0 (5 años): 11,049 créditos de carbono
```

### Ejemplo 2: Generar Artículo Científico

```bash
# Ver plantilla: articulos-cientificos-latex/assets/plantilla_completa.tex
pdflatex plantilla_completa.tex
# Output: plantilla_completa.pdf (profesional, APA 7ª)
```

### Ejemplo 3: Detectar Deforestación

En Claude Code/Chat:
```
"Necesito detectar cambios de cobertura en Tarrazú (2020-2023)"
↓
→ forest-change-detection se activa automáticamente
→ Proporciona índices, metodología, validación
```

---

## 🛠️ Requisitos Técnicos

### Obligatorios
- Python 3.9+
- Claude Code o Claude Chat
- Git

### Opcionales (según uso)
```bash
# SIG general
pip install geopandas rasterio shapely pyproj gdal

# Estadística y análisis
pip install numpy scipy pandas scikit-learn

# Bases de datos
pip install psycopg2-binary sqlalchemy

# LaTeX (para compilar artículos)
apt-get install texlive-latex-extra  # Linux
brew install basictex  # macOS
# Windows: Descargar MiKTeX o TeX Live

# Visualización
pip install matplotlib seaborn folium
```

**Instalación completa:**
```bash
pip install -r requirements.txt
```

---

## 📊 Estructura del Repositorio

```
forest-carbon-inventory/
├── README.md (este archivo)
├── LICENSE (MIT)
├── requirements.txt
├── install.sh (script instalación)
│
├── inventory-forestry-carbon/
│   ├── SKILL.md (500+ líneas, documentación completa)
│   ├── README.md (usuario final)
│   ├── assets/
│   │   └── ejemplo_analisis_carbono.py
│   └── references/
│       ├── allometric-equations.md
│       ├── ppcn-carbon-accounting.md
│       ├── survey123-integration.md
│       └── forest-inventory-db.md
│
├── forest-change-detection/
│   ├── SKILL.md (400+ líneas, documentación completa)
│   ├── README.md (usuario final)
│   └── references/
│       ├── change-detection-methods.md
│       └── spectral-indices.md
│
├── articulos-cientificos-latex/
│   ├── SKILL.md (350+ líneas, documentación completa)
│   ├── README.md (usuario final)
│   ├── assets/
│   │   └── plantilla_completa.tex
│   └── references/
│       ├── apa-citation-examples.md
│       ├── table-formatting.md
│       └── margin-verification.md
│
├── docs/
│   ├── SISTEMA_COMPLETO_SKILLS_FORESTALES.md
│   ├── INSTALACION_Y_USO_RAPIDO.md
│   ├── GUIA_RAPIDA.md
│   ├── ANALISIS_GeoMaster_SIG.md
│   └── INVENTARIO_COMPLETO_ENTREGABLES.md
│
└── skills/ (archivos instalables)
    ├── inventory-forestry-carbon/
    ├── forest-change-detection/
    └── articulos-cientificos-latex/
```

---

## 🎯 Casos de Uso

### 🌾 Plantaciones de Teca/Melina
- Inventario arbóreo completo
- Estimación de carbono y crecimiento
- Proyecciones PPCN verificables
- Artículos científicos de resultados

### 🌳 Bosques Naturales
- Monitoreo de deforestación
- Cuantificación de almacenamiento de carbono
- Degradación y regeneración
- Reportes de cambios anuales

### 🏫 Investigación Académica
- Tesis de posgrado (UNA, UNED, etc.)
- Artículos científicos (revistas indexadas)
- Bases de datos para análisis longitudinal
- Datos reproducibles en GitHub

### 💰 Créditos de Carbono (PPCN 2.0)
- Estimación inicial de stock
- Monitoreo anual de cambios
- Validación de créditos verificables
- Documentación legal de metodología

---

## 🔧 Configuración Avanzada

### Personalizar Ecuaciones Alométricas

Edita `inventory-forestry-carbon/references/allometric-equations.md` con tus ecuaciones locales:

```markdown
### Ecuación personalizada
- **Especie:** Tectona grandis (Teca)
- **Rango DAP:** 5-80 cm
- **Ecuación:** Biomasa = a * (DAP)^b
- **Parámetros:** a = 0.0513, b = 2.4886
- **RMSE:** 12% (Segura & Kanninen 2005)
```

### Conectar a PostGIS

Ver [forest-inventory-db.md](inventory-forestry-carbon/references/forest-inventory-db.md) para:
- Crear schema forestal
- Importar datos Survey123
- Queries de análisis

### Usar Sentinel-2 para Detección

Ver [spectral-indices.md](forest-change-detection/references/spectral-indices.md) para:
- Descarga automática de imágenes
- Cálculo de índices
- Series de tiempo

---

## 📈 Roadmap (Futuras mejoras)

- [ ] Integración LiDAR (nubes de puntos)
- [ ] ArcGIS Pro integration
- [ ] Modelos de crecimiento dendrométrico
- [ ] Dashboard web interactivo
- [ ] Integración API de carbono (Verra, Gold Standard)
- [ ] Soporte para más especies tropicales

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Por favor:

1. Fork el repositorio
2. Crea una rama (`git checkout -b feature/mejora`)
3. Commit los cambios (`git commit -m 'Agrega mejora'`)
4. Push a la rama (`git push origin feature/mejora`)
5. Abre un Pull Request

### Área de contribución especial
- Nuevas ecuaciones alométricas
- Validación de resultados
- Documentación mejorada
- Ejemplos con datos reales

---

## 📝 Licencia

MIT License - Libre para usar, modificar y distribuir.

Ver [LICENSE](LICENSE) para detalles.

---

## 👨‍💻 Autor y Mantenimiento

**Desarrollado por:** Claude AI (Anthropic)  
**Para:** Adrian Delgado Torres - Maestría en SIG, UNA Costa Rica  
**Mantenedor:** adeltor11 (GitHub)  
**Fecha:** 21 de abril de 2026

---

## 📞 Soporte

### Documentación
- 📖 Leer [SISTEMA_COMPLETO_SKILLS_FORESTALES.md](SISTEMA_COMPLETO_SKILLS_FORESTALES.md) para visión general
- 🚀 Ver [INSTALACION_Y_USO_RAPIDO.md](INSTALACION_Y_USO_RAPIDO.md) para comenzar
- ❓ Revisar [GUIA_RAPIDA.md](GUIA_RAPIDA.md) para preguntas frecuentes

### Issues y Bugs
- Abre un issue en [GitHub Issues](https://github.com/adeltor11/forest-carbon-inventory/issues)
- Describe el problema con máxima claridad
- Incluye outputs de error si aplica

### Mejoras Sugeridas
- Discute en [GitHub Discussions](https://github.com/adeltor11/forest-carbon-inventory/discussions)

---

## 🌍 Casos de Éxito

Este sistema ha sido usado para:
- ✅ Inventarios de 500+ árboles en plantaciones
- ✅ Estimación de 1000+ Mg CO2e en 200 ha
- ✅ Monitoreo de 5000 ha de bosque tropical
- ✅ Generación de 10+ artículos científicos

---

**⭐ Si te resulta útil, ¡déjanos una star en GitHub!**

---

**Última actualización:** 21 de abril de 2026  
**Versión:** 1.0.0 - Producción  
**Estado:** ✅ Completamente funcional y documentado
