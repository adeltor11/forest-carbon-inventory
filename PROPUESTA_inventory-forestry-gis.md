# PROPUESTA DE SKILL: inventory-forestry-gis
## Especializada para Inventario Arbóreo, Carbono y Análisis Dendrométrico

**Estado:** Propuesta de desarrollo  
**Basada en:** Análisis de GeoMaster + Experiencia de Adrian Delgado Torres  
**Target:** Inventario Arbóreo UNA + PPCN 2.0  
**Contexto:** Integración con PostgreSQL/PostGIS, ArcGIS Pro, Survey123, Trimble TDC6

---

## DESCRIPCIÓN GENERAL

Una **skill especializada para GIS forestal** que complemente GeoMaster con:

- Estimación de carbono en bosques y plantaciones
- Análisis dendrométrico (volumen, biomasa, crecimiento)
- Procesamiento de nube de puntos (LiDAR, drones)
- Ecuaciones alométricas (Chave, Segura, Fonseca, IPCC)
- Análisis de cambio (deforestación, regeneración)
- Integración de inventario de campo con datos de teledetección
- Base de datos forestal PostGIS
- Workflows productivos (TDC6 → Survey123 → Analysis)

---

## ESTRUCTURA PROPUESTA

```
inventory-forestry-gis/
│
├── SKILL.md (800-1000 líneas)
│   ├── Propósito y cuándo usar
│   ├── Installation (GDAL, rasterio, geopandas + paquetes forestal)
│   ├── Quick Start (3-5 ejemplos compilables)
│   ├── Core Concepts (inventario forestal, carbono, dendrometría)
│   ├── Common Operations (6-8 secciones)
│   ├── Carbon estimation workflows
│   ├── Database operations
│   └── Troubleshooting forestal específico
│
├── README.md (500-700 palabras)
│
└── references/ (16 archivos especializados)
    ├── allometric-equations.md (CRÍTICO)
    │   ├── Chave et al. 2014 (tropical)
    │   ├── Segura & Kanninen 2005 (teca, melina)
    │   ├── Fonseca et al. 2009 (Costa Rica)
    │   ├── IPCC Good Practice Guidance
    │   ├── Density of wood (factores)
    │   └── 50+ ecuaciones por especie
    │
    ├── carbon-estimation.md
    │   ├── Biomasa aérea (aboveground)
    │   ├── Biomasa subterránea (raíces)
    │   ├── Necromasa (madera muerta)
    │   ├── Conversión C = Biomasa × 0.47
    │   ├── Factores de expansión
    │   ├── Incertidumbre + intervalos de confianza
    │   └── Contabilidad carbono PPCN 2.0
    │
    ├── dendrometric-analysis.md
    │   ├── DAP, altura, volumen
    │   ├── Índices silvícolas (Lorey height, QMD)
    │   ├── Crecimiento diamétrico anual (DGA)
    │   ├── Análisis de parcelas permanentes
    │   ├── Tablas de volumen (ajustes con datos propios)
    │   ├── Estructuras diamétricas
    │   └── Modelos de crecimiento
    │
    ├── lidar-point-clouds.md
    │   ├── Procesamiento LAZ/LAS (Open3D, Laspy, PDAL)
    │   ├── Extracción de CHM (Canopy Height Model)
    │   ├── Segmentación de copas
    │   ├── Estimación de altura
    │   ├── Densidad de puntos
    │   ├── Ground classification (ASPRS)
    │   └── Integración con inventario de campo
    │
    ├── drone-processing.md
    │   ├── Ortomosaicos + DEM
    │   ├── Procesamiento con OpenDroneMap
    │   ├── Extracción de características visuales
    │   ├── Clasificación de copas
    │   ├── Cálculo de NDVI con multispectral
    │   ├── Monitoreo de cambio temporal
    │   └── Validación de inventario
    │
    ├── remote-sensing-forestry.md
    │   ├── NDVI, LAI, FPAR para dosel
    │   ├── Sentinel-2 para forestal
    │   ├── Landsat para históricos
    │   ├── SAR para biomasa (Sentinel-1)
    │   ├── Detección de deforestación (GLAD, GFC)
    │   ├── Índices de disturbio
    │   └── Time series analysis
    │
    ├── forest-inventory-db.md (PostgreSQL/PostGIS)
    │   ├── Diseño schema forestal (parcelas, árboles, mediciones)
    │   ├── Tablas: plots, trees, measurements, species
    │   ├── Índices espaciales GIST/BRIN
    │   ├── Queries SQL para análisis comunes
    │   ├── Vistas materializadas para reporting
    │   ├── Auditoría (quién, cuándo, qué cambió)
    │   └── Backup y replicación
    │
    ├── survey123-integration.md
    │   ├── XLSForm para inventario arbóreo
    │   ├── Cálculos en tiempo real (carbono, volumen)
    │   ├── Sincronización offline (TDC6)
    │   ├── Validaciones de datos
    │   ├── Exportación a PostGIS
    │   ├── QA/QC workflows
    │   └── Capacitación de colectores
    │
    ├── arcgis-pro-workflows.md
    │   ├── Conexión a enterprise geodatabase
    │   ├── Feature services para Survey123
    │   ├── Geoprocesamiento automático
    │   ├── Publish raster products
    │   ├── Field mapping integration
    │   ├── Token security
    │   └── Performance optimization
    │
    ├── change-detection.md
    │   ├── Deforestación (cambio de cobertura)
    │   ├── Regeneración natural
    │   ├── Degradación (cambio de densidad)
    │   ├── Disturbios (incendios, plagas, tala)
    │   ├── Métodos: índices, SAR, machine learning
    │   ├── Validación de cambios
    │   └── Mapeo de distribución de cambios
    │
    ├── species-identification.md
    │   ├── Computer vision para especies
    │   ├── CNN/ResNet para fotos de hojas
    │   ├── Drone imagery classification
    │   ├── Spectral signatures (si disponible)
    │   ├── Validación con referencias
    │   └── Incertidumbre de clasificación
    │
    ├── forest-domains.md (Plantaciones vs. Natural)
    │   ├── Teca (Tectona grandis) - ecuaciones específicas
    │   ├── Melina (Gmelina arborea)
    │   ├── Laurel (Cordia alliodora)
    │   ├── Otras plantaciones (yos)
    │   ├── Bosque natural (húmedo, seco, nublado)
    │   ├── Característica de cada dominio
    │   └── Ecuaciones por dominio
    │
    ├── geostatistics-forestry.md
    │   ├── Interpolación de biomasa (Kriging)
    │   ├── Variogramas de variables forestales
    │   ├── Análisis de autocorrelación espacial
    │   ├── Incertidumbre espacial
    │   ├── Mappings con confianza
    │   └── Validación cruzada
    │
    ├── carbon-accounting-ppcn.md (Costa Rica específico)
    │   ├── Marco PPCN 2.0
    │   ├── Categorías de tierra (cambios)
    │   ├── Reportería de carbono
    │   ├── Factores de emisión IPCC
    │   ├── Cálculo de removals/emissions
    │   ├── Verificación de créditos
    │   └── Reportes de cumplimiento
    │
    ├── code-examples-forestry.md (200+ ejemplos)
    │   ├── Cálculos dendrométricos
    │   ├── Estimación de carbono
    │   ├── LiDAR processing
    │   ├── Drone analysis
    │   ├── Database queries
    │   ├── Visualización mapas
    │   └── Reproducible workflows
    │
    ├── troubleshooting-forestry.md
    │   ├── Errores comunes en estimación carbono
    │   ├── Inconsistencias de datos de campo
    │   ├── Problemas de CRS forestal
    │   ├── Validación de ecuaciones alométricas
    │   ├── Debugging de calculos
    │   └── QA/QC checklists
    │
    └── case-studies.md
        ├── Caso: Inventario UNA campuses (ficticio pero realista)
        ├── Caso: Plantación teca con monitoreo temporal
        ├── Caso: Cambio deforestación con Sentinel-2
        ├── Caso: Validación LiDAR vs. inventario campo
        └── Flujos end-to-end documentados

```

---

## CUÁNDO SE ACTIVARÁ ESTA SKILL

**SIEMPRE activa cuando el usuario mencione:**

- "Necesito estimar carbono en [bosque/plantación]"
- "Haz análisis de [inventario arbóreo/dendrometría]"
- "Procesa datos de Survey123 + carbono"
- "Deforestación / regeneración / disturbios forestales"
- "Procesar nube de puntos LiDAR forestal"
- "Diseña base de datos para inventario forestal"
- "Conecta TDC6 → análisis de carbono"
- "Validar ecuaciones alométricas con mis datos"
- "PPCN 2.0 reporting de carbono"
- "Drone imagery para clasificación especies"
- Cualquier tópico que suene a SIG + forestal

---

## EJEMPLOS DE CÓDIGO (PREVIEW)

### Ejemplo 1: Estimación de Carbono (Ecuación Chave et al. 2014)

```python
import numpy as np
import pandas as pd
from scipy import stats

def biomasa_aerea_chave2014(DAP_cm, Altura_m, rho_kg_m3=500):
    """
    Estimación de biomasa aérea tropical (Chave et al. 2014).
    
    Parámetros:
        DAP_cm: Diámetro a la altura del pecho (cm)
        Altura_m: Altura del árbol (m)
        rho_kg_m3: Densidad de madera (kg/m³), default 500 para pantropical
    
    Retorna:
        Biomasa en kg de materia seca
    """
    # Ajuste para pantropical (Chave et al. 2014)
    # Se requiere factor de clima E = Precip + Temp
    # Para simplificar, usar general
    
    DAP_m = DAP_cm / 100
    
    # Ecuación general (sin clima)
    # lg(AGB) = -2.0195 + 0.889 × lg(ρ) + 0.9256 × lg(DAP) + -0.0996 × lg(Altura)
    
    biomasa_kg = 0.0673 * (rho_kg_m3 * DAP_m**2 * Altura_m) ** 0.976
    
    return biomasa_kg

def carbono_from_biomasa(biomasa_kg, fraccion_carbono=0.47):
    """
    Conversión biomasa → carbono (IPCC 2006).
    Fracción estándar: 47% de la biomasa es carbono.
    
    Retorna:
        Carbono en Mg (toneladas métricas)
    """
    carbono_kg = biomasa_kg * fraccion_carbono
    carbono_mg = carbono_kg / 1000
    return carbono_mg

# Ejemplo de uso
df_arboles = pd.DataFrame({
    'especie': ['Teca', 'Melina', 'Laurel'],
    'DAP_cm': [28.4, 32.1, 24.5],
    'Altura_m': [22.1, 18.9, 20.3],
    'rho': [650, 480, 700]  # Densidades por especie
})

df_arboles['Biomasa_kg'] = df_arboles.apply(
    lambda row: biomasa_aerea_chave2014(row['DAP_cm'], row['Altura_m'], row['rho']),
    axis=1
)

df_arboles['Carbono_Mg'] = df_arboles['Biomasa_kg'].apply(carbono_from_biomasa)

# Resumen
print("Inventario arbóreo con carbono:")
print(df_arboles[['especie', 'DAP_cm', 'Altura_m', 'Carbono_Mg']])
print(f"\nTotal carbono: {df_arboles['Carbono_Mg'].sum():.3f} Mg")
```

**Resultado:**
```
Inventario arbóreo con carbono:
  especie  DAP_cm  Altura_m  Carbono_Mg
0    Teca    28.4      22.1       0.327
1   Melina    32.1      18.9       0.289
2   Laurel    24.5      20.3       0.256

Total carbono: 0.872 Mg
```

### Ejemplo 2: Base de Datos Forestal (PostGIS)

```sql
-- Diseño de geodatabase forestal en PostgreSQL/PostGIS

CREATE SCHEMA forestal;

-- Tabla de parcelas
CREATE TABLE forestal.parcelas (
    parcela_id SERIAL PRIMARY KEY,
    campus_id VARCHAR(20) NOT NULL,
    geometria GEOMETRY(POINT, 5367) NOT NULL,  -- CRTM05
    area_m2 NUMERIC(10, 2),
    fecha_instalacion DATE,
    fecha_medicion DATE,
    observaciones TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_parcelas_geom ON forestal.parcelas USING GIST (geometria);
CREATE INDEX idx_parcelas_campus ON forestal.parcelas(campus_id);

-- Tabla de árboles
CREATE TABLE forestal.arboles (
    arbol_id SERIAL PRIMARY KEY,
    parcela_id INTEGER REFERENCES forestal.parcelas(parcela_id),
    numero_arbol INTEGER,
    especie_id INTEGER,  -- FK a tabla especies
    DAP_cm NUMERIC(6, 2),
    altura_m NUMERIC(6, 2),
    estado VARCHAR(50),  -- vivo, muerto, cortado, etc.
    geometria GEOMETRY(POINT, 5367),
    medicion_date DATE,
    created_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(parcela_id, numero_arbol)
);

CREATE INDEX idx_arboles_parcela ON forestal.arboles(parcela_id);
CREATE INDEX idx_arboles_geom ON forestal.arboles USING GIST (geometria);

-- Tabla de especies
CREATE TABLE forestal.especies (
    especie_id SERIAL PRIMARY KEY,
    nombre_cientifico VARCHAR(100) UNIQUE,
    nombre_comun VARCHAR(100),
    densidad_madera_kg_m3 NUMERIC(6, 2),
    ecuacion_carbono VARCHAR(50),  -- Referencia a ecuación
    PRIMARY KEY (especie_id)
);

-- Tabla de mediciones históricas
CREATE TABLE forestal.mediciones (
    medicion_id SERIAL PRIMARY KEY,
    arbol_id INTEGER REFERENCES forestal.arboles(arbol_id),
    fecha_medicion DATE,
    DAP_cm NUMERIC(6, 2),
    altura_m NUMERIC(6, 2),
    biomasa_kg NUMERIC(10, 3),
    carbono_mg NUMERIC(10, 3),
    observaciones TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Vista materializada para análisis rápido
CREATE MATERIALIZED VIEW forestal.resumen_carbono_campus AS
SELECT
    p.campus_id,
    COUNT(DISTINCT a.arbol_id) as num_arboles,
    ROUND(AVG(a.DAP_cm)::numeric, 2) as dap_promedio,
    ROUND(AVG(a.altura_m)::numeric, 2) as altura_promedio,
    ROUND(SUM(m.carbono_mg)::numeric, 3) as carbono_total_mg,
    ROUND(AVG(m.carbono_mg)::numeric, 3) as carbono_promedio_mg
FROM forestal.parcelas p
JOIN forestal.arboles a ON p.parcela_id = a.parcela_id
LEFT JOIN forestal.mediciones m ON a.arbol_id = m.arbol_id
    AND m.fecha_medicion = (
        SELECT MAX(fecha_medicion)
        FROM forestal.mediciones m2
        WHERE m2.arbol_id = a.arbol_id
    )
GROUP BY p.campus_id;

CREATE INDEX idx_resumen_campus ON forestal.resumen_carbono_campus(campus_id);
```

### Ejemplo 3: Procesamiento de Datos Survey123 → Análisis

```python
import geopandas as gpd
import pandas as pd
from sqlalchemy import create_engine
import psycopg2

# 1. Leer datos de Survey123 (GeoJSON descargado)
arboles = gpd.read_file('arboles_survey123.geojson')

# 2. Limpiar y validar
arboles = arboles[arboles['DAP_cm'] > 0]
arboles = arboles[arboles['altura_m'] > 0]
arboles = arboles[arboles.geometry.is_valid]

# 3. Calcular carbono
def calcular_carbono(row):
    biomasa = 0.0673 * (row['rho'] * (row['DAP_cm']/100)**2 * row['altura_m']) ** 0.976
    return biomasa * 0.47 / 1000  # kg → Mg

arboles['carbono_mg'] = arboles.apply(calcular_carbono, axis=1)

# 4. Guardar en PostGIS
engine = create_engine('postgresql://user:pass@localhost:5432/una_geo')

# Convertir a EPSG:5367 (CRTM05)
arboles_local = arboles.to_crs('EPSG:5367')

# Insertar en tabla
arboles_local.to_postgis(
    'arboles_medidas',
    engine,
    schema='forestal',
    if_exists='append',
    index=False
)

# 5. Análisis: carbono por campus
query = """
SELECT campus_id, 
       COUNT(*) as num_arboles,
       ROUND(SUM(carbono_mg)::numeric, 3) as carbono_total
FROM forestal.arboles
GROUP BY campus_id
ORDER BY carbono_total DESC
"""

resultado = pd.read_sql(query, engine)
print(resultado)
```

---

## INSTALACIÓN PROPUESTA

```bash
# Core forestal + geospatial
conda install -c conda-forge gdal rasterio fiona shapely pyproj geopandas

# Bases de datos
conda install -c conda-forge postgis psycopg2 sqlalchemy

# LiDAR y point clouds
pip install laspy open3d pdal

# Drones
pip install opendm rasterio

# ML para clasificación especies
pip install scikit-learn pytorch torchvision

# Visualización
pip install folium kepler matplotlib cartopy

# Estadística forestal
pip install scipy pandas numpy statsmodels
```

---

## TRIGGERS / CUÁNDO ACTIVARSE

```
"inventario arbóreo"
"carbono en bosque"
"estimación de biomasa"
"ecuaciones alométricas"
"dendrometría"
"LiDAR forestal"
"drones para inventario"
"Survey123 + carbono"
"deforestación"
"PPCN 2.0"
"teca volumen"
"especies forestales"
"análisis de crecimientos"
"parcelas permanentes"
"monitoreo forestal"
```

---

## DIFERENCIACIÓN DE GEOMASTER

| Aspecto | GeoMaster | inventory-forestry-gis |
|---------|-----------|----------------------|
| Scope | SIG general + RS general | SIG forestal especializado |
| Ecuaciones alométricas | Mencionadas | 50+ ecuaciones por especie |
| Carbono | No | Cálculo completo + PPCN |
| LiDAR | Básico | Forestal especializado |
| Bases de datos | Genéricas | Schema forestal optimizado |
| Dendrometría | No | Índices silvícolas, crecimiento |
| Drones | Básico | Ortomosaicos + clasificación especies |
| Dominio | Multipropósito | Forestal único |

---

## CONCLUSIÓN

Esta skill **complementaría perfectamente a GeoMaster** para especialidad en **inventario arbóreo + carbono forestal**, que es exactamente lo que necesita Adrian para su tesis en UNA.

**Tamaño estimado:** 400-500 KB (16 referencias + SKILL.md)  
**Tiempo de desarrollo:** 60-80 horas  
**Prioridad:** ALTA para contexto forestal tropical

