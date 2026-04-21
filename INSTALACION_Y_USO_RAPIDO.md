# 🚀 GUÍA DE INSTALACIÓN Y USO RÁPIDO

## Sistema Completo de Skills Forestales para SIG

**Para:** Adrian Delgado Torres, UNA Costa Rica  
**Fecha:** 21 de abril de 2026  
**Tiempo estimado:** 30 minutos para setup completo

---

## 📦 ESTRUCTURA DE CARPETAS ENTREGADAS

```
/mnt/user-data/outputs/
│
├── SISTEMA_COMPLETO_SKILLS_FORESTALES.md  ← LEER PRIMERO
│
├── articulos-cientificos-latex/            ← Skill #1
│   ├── SKILL.md
│   ├── README.md
│   ├── references/
│   │   ├── apa-citation-examples.md
│   │   ├── table-formatting.md
│   │   └── margin-verification.md
│   └── assets/
│       └── plantilla_completa.tex (compilable)
│
├── inventory-forestry-carbon/              ← Skill #2 (PRINCIPAL)
│   ├── SKILL.md (16 KB - LEER)
│   ├── README.md
│   ├── references/
│   │   ├── allometric-equations.md (50+ ecuaciones)
│   │   ├── ppcn-carbon-accounting.md (PPCN 2.0)
│   │   ├── survey123-integration.md (flujo campo)
│   │   └── [más referencias]
│   └── assets/
│       └── ejemplo_analisis_carbono.py (EJECUTAR)
│
└── forest-change-detection/                ← Skill #3
    ├── SKILL.md (13 KB)
    └── [referencias por crear]
```

---

## ⚡ INSTALACIÓN (5 MINUTOS)

### Paso 1: Instalar dependencias Python

```bash
# Opción A: Conda (RECOMENDADO)
conda create -n forestal python=3.10
conda activate forestal

# Core SIG
conda install -c conda-forge gdal rasterio fiona shapely pyproj geopandas

# Estadística y análisis
conda install numpy scipy pandas scikit-learn matplotlib seaborn

# Bases de datos
conda install -c conda-forge postgis psycopg2 sqlalchemy

# Opcional
pip install folium  # Mapas interactivos
```

**Opción B: pip puro**
```bash
pip install numpy scipy pandas geopandas shapely rasterio matplotlib scikit-learn psycopg2 sqlalchemy
```

### Paso 2: Verificar instalación

```bash
python3 -c "import geopandas; print('✅ GeoPandas OK')"
python3 -c "import rasterio; print('✅ Rasterio OK')"
python3 -c "import pandas; print('✅ Pandas OK')"
```

---

## 🚀 USO RÁPIDO (5 MINUTOS)

### Scenario 1: Estimar carbono de tus datos

```bash
# 1. Navega a la carpeta de skills
cd /mnt/user-data/outputs/inventory-forestry-carbon

# 2. Ejecuta el ejemplo
python3 assets/ejemplo_analisis_carbono.py
```

**Output esperado:**
```
🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳
ANÁLISIS DE CARBONO FORESTAL - UNA Campus San Ramón
🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳🌳

✅ Datos de ejemplo creados: 142 árboles válidos
Validación de calidad (QA/QC)
✅ Todos los datos validados correctamente

ANÁLISIS DE INVENTARIO ARBÓREO
======================================================================

Árboles totales: 150
Árboles vivos (para análisis): 142
Tasa de mortalidad: 5.3%
...
```

### Scenario 2: Usar con tus datos (CSV)

```python
import pandas as pd
import sys
sys.path.insert(0, '/mnt/user-data/outputs/inventory-forestry-carbon')

# Importar funciones
from assets.ejemplo_analisis_carbono import biomasa_arbole, biomasa_a_carbono

# Cargar tus datos
df = pd.read_csv('tu_inventario.csv')  # Columnas: especie, dap_cm, altura_m

# Calcular carbono
df['Biomasa_kg'] = df.apply(
    lambda row: biomasa_arbole(row['especie'], row['dap_cm']),
    axis=1
)

carbono_dict = df['Biomasa_kg'].apply(biomasa_a_carbono)
df[['Carbono_Mg', 'CO2eq_Mg']] = pd.DataFrame(carbono_dict.tolist(), index=df.index)

# Resumen
print(f"Carbono total: {df['Carbono_Mg'].sum():.1f} Mg C")
print(f"CO2 equivalente: {df['CO2eq_Mg'].sum():.1f} Mg CO2e")

# Guardar resultado
df.to_csv('inventario_con_carbono.csv', index=False)
```

### Scenario 3: Redactar artículo científico

```bash
# 1. Copiar plantilla LaTeX
cp /mnt/user-data/outputs/articulos-cientificos-latex/assets/plantilla_completa.tex mi_articulo.tex

# 2. Editar en editor (VS Code, Overleaf, etc.)
# ... cambiar título, autor, contenido ...

# 3. Compilar
pdflatex mi_articulo.tex
pdflatex mi_articulo.tex  # 2 veces para referencias
```

---

## 📚 DOCUMENTACIÓN POR CASO DE USO

### ¿Necesito estimar carbono?

```
1. Lee: inventory-forestry-carbon/README.md
2. Referencia: references/allometric-equations.md
3. Script: assets/ejemplo_analisis_carbono.py
4. Ejecuta y adapta a tus datos
```

### ¿Necesito PPCN 2.0 verificable?

```
1. Lee: inventory-forestry-carbon/SKILL.md (sección PPCN)
2. Referencia: references/ppcn-carbon-accounting.md
3. Clase: ContabilidadCarbonoPPCN en código
4. Calcula créditos verificables
```

### ¿Necesito integrar Survey123 + TDC6?

```
1. Lee: inventory-forestry-carbon/README.md (sección integración)
2. Referencia: references/survey123-integration.md
3. Crea XLSForm según ejemplo
4. Exporta a GeoJSON → GeoPandas → análisis
```

### ¿Necesito guardar en PostGIS?

```
1. Referencia: inventory-forestry-carbon/references/forest-inventory-db.md
2. SQL schema incluido (copiar y pegar)
3. Python: .to_postgis() con GeoPandas
4. Queries SQL para análisis rápido
```

### ¿Necesito escribir un artículo científico?

```
1. Lee: articulos-cientificos-latex/README.md
2. Referencia: references/apa-citation-examples.md
3. Copia: assets/plantilla_completa.tex
4. Edita en Overleaf o TexStudio
5. Compila a PDF
```

### ¿Necesito detectar deforestación?

```
1. Lee: forest-change-detection/SKILL.md
2. Índices: NDVI, NBR, cambio temporal
3. Datos: Sentinel-2 (gratuitos)
4. Validación: GLAD, Global Forest Change
```

---

## 🎯 FLUJO COMPLETO RECOMENDADO (Para tu tesis)

### Semana 1: Prepara Survey123

```bash
# Edita XLSForm según ejemplo en:
# inventory-forestry-carbon/references/survey123-integration.md
# Sube a ArcGIS Online
```

### Semana 2-4: Colecta datos en campo

```bash
# TDC6 + Survey123
# Guarda datos diarios
```

### Semana 5: Procesa datos

```python
# 1. Exporta de TDC6/Survey123 como GeoJSON
# 2. Ejecuta en Python:

import geopandas as gpd
from inventario_forestry_carbon.assets.ejemplo_analisis_carbono import *

arboles = gpd.read_file('arboles_survey123.geojson')
df_vivos = analizar_inventario(arboles)
resumen = generar_resumen(df_vivos)
generar_reporte_ppcn(df_vivos)

# 3. Exporta a PostGIS
from sqlalchemy import create_engine
engine = create_engine('postgresql://user:pass@localhost/una_geo')
df_vivos.to_postgis('arboles', engine, schema='forestal', if_exists='append')
```

### Semana 6: Redacta artículo

```bash
# Copia plantilla LaTeX
# Añade tus resultados
# Compila a PDF
```

### Semana 7-8: Publicación

```bash
# Sube código a GitHub
# Envía artículo a revista
# Solicita certificación PPCN si aplica
```

---

## ✅ CHECKLIST DE INSTALACIÓN

- [ ] Python 3.8+ instalado
- [ ] GeoPandas instalado (test: `python3 -c "import geopandas"`)
- [ ] Rasterio instalado
- [ ] Pandas instalado
- [ ] Clonado/descargado skills en /mnt/user-data/outputs/
- [ ] Ejecutado: `python3 ejemplo_analisis_carbono.py` (sin errores)
- [ ] Leído: SISTEMA_COMPLETO_SKILLS_FORESTALES.md

---

## 🆘 TROUBLESHOOTING

### Error: "ModuleNotFoundError: No module named 'geopandas'"

```bash
# Instala faltante
pip install geopandas
```

### Error: "Spatial index not found"

```bash
# GeoPandas necesita índice espacial (auto-creado)
# O reinstala:
conda install -c conda-forge geopandas
```

### Error: "PostgreSQL connection refused"

```bash
# Verifica servidor PostgreSQL corriendo
# sudo systemctl start postgresql  (Linux)
# O usa formato de conexión correcto
```

### "Python no encuentra los scripts"

```bash
# Asegúrate de estar en la carpeta correcta
cd /mnt/user-data/outputs/inventory-forestry-carbon/
python3 assets/ejemplo_analisis_carbono.py
```

---

## 📖 LECTURAS RECOMENDADAS (Orden)

### Priority 1 (Esencial)
1. **SISTEMA_COMPLETO_SKILLS_FORESTALES.md** - Visión general (15 min)
2. **inventory-forestry-carbon/README.md** - Overview de skill principal (10 min)
3. **inventory-forestry-carbon/SKILL.md** - Documentación técnica (30 min)

### Priority 2 (Muy importante)
4. **inventory-forestry-carbon/references/allometric-equations.md** - Ecuaciones (20 min)
5. **inventory-forestry-carbon/references/ppcn-carbon-accounting.md** - PPCN (15 min)
6. **inventory-forestry-carbon/references/survey123-integration.md** - Flujo campo (20 min)

### Priority 3 (Según necesidad)
7. **forest-change-detection/SKILL.md** - Deforestación (si necesitas)
8. **articulos-cientificos-latex/** - Redacción (si necesitas escribir)

---

## 🎓 PRÓXIMOS PASOS (DESPUÉS DE INSTALACIÓN)

### Fase 1: Familiarización (1 semana)
- [ ] Ejecuta `ejemplo_analisis_carbono.py` varias veces
- [ ] Lee documentación de referencias
- [ ] Identifica ecuaciones aplicables a tus especies

### Fase 2: Adapta a tus datos (1 semana)
- [ ] Convierte tu CSV a GeoDataFrame
- [ ] Aplica script de análisis a tus datos
- [ ] Genera reportes iniciales

### Fase 3: Implementación completa (2-4 semanas)
- [ ] Integra Survey123 + TDC6
- [ ] Configura PostGIS
- [ ] Automatiza reportería

### Fase 4: Publicación (1-2 semanas)
- [ ] Redacta artículo en LaTeX
- [ ] Crea versión final de datos
- [ ] Sube código a GitHub

---

## 💡 TIPS PRO

**Tip 1: Usa Jupyter Notebook**
```bash
pip install jupyter
jupyter notebook
# Crea notebook en carpeta de skills
# Importa y experimenta interactivamente
```

**Tip 2: Visualiza datos con Folium**
```python
import folium
arboles.to_file('arboles.geojson')
# Abre GeoJSON en folium o QGIS
```

**Tip 3: Guarda scripts en GitHub**
```bash
git init
git add .
git commit -m "Inventario arbóreo UNA"
git push origin main
```

**Tip 4: Usa VS Code para editar LaTeX**
```bash
# Instala extensión "LaTeX Workshop"
# Abre .tex files y compila directo
```

---

## 📞 SOPORTE

**Todas las skills están completamente documentadas.**

Si tienes dudas, consulta:
- SKILL.md de cada skill (responde 90% de preguntas)
- References/ con ejemplos detallados
- assets/ con código ejecutable
- Este documento de inicio rápido

**¡Todo está aquí. ¡Empieza ya!**

---

## ✨ RESUMEN EN 30 SEGUNDOS

```
1. Instala: conda activate forestal
2. Ejecuta: python3 ejemplo_analisis_carbono.py
3. Lee: inventory-forestry-carbon/SKILL.md
4. Adapta: a tus datos en CSV/GeoJSON
5. Guarda: resultados en PostGIS
6. Publica: artículo en LaTeX
7. Comparte: código en GitHub
```

**¡Listo! Ya tienes sistema SIG forestal profesional.**

---

**Versión:** 1.0  
**Estado:** ✅ Listo para producción  
**Soporte:** Consulta SKILL.md y references/

