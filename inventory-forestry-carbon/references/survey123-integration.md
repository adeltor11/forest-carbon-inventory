# Survey123 + TDC6 → PostGIS Integration Guide

Flujo completo desde colección de datos en campo hasta análisis en Python y almacenamiento en PostGIS.

## Tabla de Contenidos
1. Arquitectura del sistema
2. XLSForm para inventario arbóreo
3. Procesamiento TDC6
4. Validación y QA/QC
5. Exportación a PostGIS
6. Consultas y análisis

---

## 1. ARQUITECTURA DEL SISTEMA

```
CAMPO                           ESCRITORIO
┌─────────────────┐            ┌──────────────────────┐
│   Trimble TDC6  │            │  ArcGIS Survey123    │
│  (GPS + datos)  │────────────│  (formulario web)    │
└─────────────────┘            └──────────────────────┘
        │                              │
        └──────────────┬───────────────┘
                       │
              (exportar GeoJSON)
                       │
                       ▼
         ┌─────────────────────────┐
         │  GeoPandas (validación) │
         │  Python notebook        │
         │  • Limpiar datos        │
         │  • Calcular carbono     │
         │  • Detectar outliers    │
         └─────────────────────────┘
                       │
                       ▼
          ┌──────────────────────────┐
          │ PostgreSQL + PostGIS    │
          │ Geodatabase forestal    │
          │ (almacenamiento)        │
          └──────────────────────────┘
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
      ArcGIS Pro   Python        Reportes
      (visualización) Analysis   (PPCN)
```

---

## 2. XLSFORM PARA INVENTARIO ARBÓREO

Ejemplo de formulario Survey123 para colección de datos dendrométricos:

### A. Estructura básica (survey.xlsx)

```
type                | name           | label                    | required
text                | parcela_id     | ID de parcela           | yes
geopoint            | ubicacion      | Ubicación de árbol      | yes
integer             | numero_arbol   | Número del árbol        | yes
select_one especies | especie        | Especie                 | yes
decimal             | dap_cm         | DAP (cm)                | yes
decimal             | altura_m       | Altura total (m)        | yes
select_one estado   | estado         | Estado del árbol        | yes
text                | observaciones  | Observaciones           | no
```

### B. Lista de opciones (choices.xlsx)

```
list_name  | name          | label
especies   | teca          | Teca (Tectona grandis)
especies   | melina        | Melina (Gmelina arborea)
especies   | laurel        | Laurel (Cordia alliodora)
especies   | noni          | Noni (Morinda citrifolia)
especies   | guanacaste    | Guanacaste (Enterolobium cyclocarpum)
especies   | otra          | Otra especie

estado     | vivo          | Vivo (sano)
estado     | enfermo       | Enfermo/dañado
estado     | muerto        | Muerto en pie
estado     | cortado       | Cortado/tumbado
```

### C. Cálculos en Survey123

```
type       | name           | label              | calculation
decimal    | dap_m          | DAP en metros      | ${dap_cm}/100
calculate  | biomasa_kg     | Biomasa (kg)       | 0.2524 * pow(${dap_cm}, 2.0994)
calculate  | carbono_mg     | Carbono (Mg)       | ${biomasa_kg} * 0.47 / 1000
calculate  | co2_eq_mg      | CO2 equivalente    | ${carbono_mg} * 3.667
```

### D. Validaciones

```
type | name      | constraint                          | constraint_message
     | dap_cm    | . > 0 and . < 150                  | DAP debe estar 0-150 cm
     | altura_m  | . > 2 and . < 80                   | Altura debe estar 2-80 m
     | altura_m  | . / (${dap_cm}/100) > 20          | H/DAP > 20 (revisar)
```

### E. Publicación en ArcGIS

```
1. Convertir XLS a JSON y subir a ArcGIS Online
2. Crear Feature Service con:
   - Geometric type: Point
   - CRS: EPSG:5367 (CRTM05 Costa Rica)
   - Índice espacial: habilitado
   - Atributos editables: sí

3. Link Survey123: 
   https://survey123.arcgis.com/share/[survey-id]
```

---

## 3. PROCESAMIENTO TDC6

### Exportar datos de Trimble TDC6

```
1. En TDC6:
   ├─ Datos colectados → Project
   ├─ Export → GeoJSON
   └─ Guardar como: arboles_tdc6.geojson

2. Transferir a PC:
   USB → Escritorio → Carpeta /datos_campo/
```

### Limpiar y validar TDC6 en Python

```python
import geopandas as gpd
import pandas as pd
import numpy as np

# 1. Leer archivo GeoJSON de TDC6
arboles_tdc = gpd.read_file('arboles_tdc6.geojson')

print(f"Total puntos: {len(arboles_tdc)}")
print(f"Columnas: {arboles_tdc.columns.tolist()}")
print(f"CRS: {arboles_tdc.crs}")

# 2. Verificar geometría
print(f"Geometría válida: {arboles_tdc.geometry.is_valid.sum()}/{len(arboles_tdc)}")

arboles_tdc = arboles_tdc[arboles_tdc.geometry.is_valid]

# 3. Convertir a CRTM05 si es necesario
if arboles_tdc.crs != 'EPSG:5367':
    print(f"Reproyectando de {arboles_tdc.crs} a EPSG:5367")
    arboles_tdc = arboles_tdc.to_crs('EPSG:5367')

# 4. Estandarizar nombres de columnas
arboles_tdc.columns = [col.lower().replace(' ', '_') for col in arboles_tdc.columns]

# 5. Verificar atributos críticos
columnas_requeridas = ['dap_cm', 'altura_m', 'especie']
faltantes = [col for col in columnas_requeridas if col not in arboles_tdc.columns]
if faltantes:
    print(f"⚠️ Columnas faltantes: {faltantes}")

print("✅ TDC6 importado correctamente")
```

---

## 4. INTEGRACIÓN SURVEY123

### Descargar datos de Survey123

```python
from arcgis.gis import GIS
from arcgis.features import FeatureLayerCollection
import geopandas as gpd

# Conectar a ArcGIS Online
gis = GIS("https://www.arcgis.com", username="user@una.cr", password="password")

# Buscar feature service
items = gis.content.search('title:Inventario Arbóreo UNA')
if items:
    item = items[0]
    
    # Exportar a GeoJSON
    print("Exportando datos...")
    url = f"{item.url}/0/query?where=1=1&outSR=5367&f=geojson"
    
    arboles_survey = gpd.read_file(url)
    
    print(f"✅ {len(arboles_survey)} árboles descargados")
    print(arboles_survey.head())
```

### Combinar TDC6 + Survey123

```python
# Si tienes datos en AMBOS sistemas (combinar)
arboles_combined = pd.concat([
    arboles_tdc,
    arboles_survey
], ignore_index=True)

# Eliminar duplicados espaciales (mismo árbol en 2 métodos)
arboles_combined = arboles_combined.drop_duplicates(
    subset=['geometry'],
    keep='first'
)

print(f"Total combinado: {len(arboles_combined)} árboles únicos")
```

---

## 5. VALIDACIÓN Y QA/QC

### Script de validación completa

```python
def validar_inventario_completo(gdf):
    """
    Validación exhaustiva de datos de inventario.
    Retorna reporte detallado.
    """
    
    reporte = {}
    
    # 1. Integridad de datos
    reporte['Total_puntos'] = len(gdf)
    reporte['Geometria_valida'] = gdf.geometry.is_valid.sum()
    reporte['Falta_geometria'] = gdf.geometry.isna().sum()
    
    # 2. Atributos críticos
    reporte['DAP_valido'] = ((gdf['dap_cm'] > 0) & (gdf['dap_cm'] < 150)).sum()
    reporte['DAP_faltante_o_erroneo'] = len(gdf) - reporte['DAP_valido']
    
    reporte['Altura_valido'] = ((gdf['altura_m'] > 0) & (gdf['altura_m'] < 80)).sum()
    reporte['Altura_faltante_o_erronea'] = len(gdf) - reporte['Altura_valido']
    
    # 3. Relaciones esperadas (H/DAP ratio)
    gdf['ratio_h_dap'] = gdf['altura_m'] / (gdf['dap_cm'] / 100)
    ratio_bajo = (gdf['ratio_h_dap'] < 20).sum()  # Anormal si < 20
    reporte['Alerta_altura_baja'] = ratio_bajo
    
    # 4. Duplicados espaciales
    duplicados = gdf.geometry.duplicated().sum()
    reporte['Duplicados_espaciales'] = duplicados
    
    # 5. Clasificación de especies
    if 'especie' in gdf.columns:
        reporte['Especies_identificadas'] = gdf['especie'].nunique()
        reporte['Arboles_sin_especie'] = gdf['especie'].isna().sum()
    
    # 6. Estado sanitario
    if 'estado' in gdf.columns:
        reporte['Arboles_vivos'] = (gdf['estado'] == 'vivo').sum()
        reporte['Arboles_muertos'] = (gdf['estado'] == 'muerto').sum()
    
    # 7. CRS
    reporte['CRS'] = str(gdf.crs)
    
    return reporte

# Usar
reporte = validar_inventario_completo(arboles_survey)

print("=" * 60)
print("REPORTE DE VALIDACIÓN")
print("=" * 60)
for clave, valor in reporte.items():
    print(f"{clave:.<40} {valor}")

# Limpiar datos problemáticos
arboles_limpios = arboles_survey[
    (arboles_survey['dap_cm'] > 0) &
    (arboles_survey['dap_cm'] < 150) &
    (arboles_survey['altura_m'] > 0) &
    (arboles_survey['altura_m'] < 80) &
    (arboles_survey.geometry.is_valid)
].copy()

print(f"\n✅ {len(arboles_limpios)} árboles válidos para análisis")
```

---

## 6. EXPORTACIÓN A POSTGIS

### Crear schema en PostgreSQL

```sql
-- Conectar a base de datos UNA
-- psql -U usuario -d una_geo

CREATE SCHEMA IF NOT EXISTS forestal;

-- Tabla de parcelas
CREATE TABLE forestal.parcelas (
    parcela_id SERIAL PRIMARY KEY,
    campus_id VARCHAR(50),
    nombre VARCHAR(100),
    area_ha NUMERIC(8,2),
    fecha_instalacion DATE,
    fecha_ultima_medicion DATE,
    observaciones TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla principal de árboles
CREATE TABLE forestal.arboles (
    arbol_id SERIAL PRIMARY KEY,
    parcela_id INTEGER REFERENCES forestal.parcelas(parcela_id),
    numero_arbol INTEGER,
    especie VARCHAR(100),
    dap_cm NUMERIC(6,2),
    altura_m NUMERIC(6,2),
    estado VARCHAR(50),
    biomasa_kg NUMERIC(12,3),
    carbono_mg NUMERIC(12,3),
    co2_eq_mg NUMERIC(12,3),
    geometria GEOMETRY(POINT, 5367),
    fecha_medicion DATE,
    colector VARCHAR(50),
    metodo VARCHAR(50),  -- 'TDC6', 'Survey123', 'manual'
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Índices para performance
CREATE INDEX idx_arboles_parcela ON forestal.arboles(parcela_id);
CREATE INDEX idx_arboles_especie ON forestal.arboles(especie);
CREATE INDEX idx_arboles_geom ON forestal.arboles USING GIST(geometria);
CREATE INDEX idx_arboles_fecha ON forestal.arboles(fecha_medicion);

-- Vista materializada de resumen por campus
CREATE MATERIALIZED VIEW forestal.resumen_carbono_campus AS
SELECT
    p.campus_id,
    COUNT(DISTINCT a.arbol_id) as num_arboles,
    COUNT(DISTINCT a.parcela_id) as num_parcelas,
    ROUND(AVG(a.dap_cm)::numeric, 2) as dap_promedio,
    ROUND(AVG(a.altura_m)::numeric, 2) as altura_promedio,
    ROUND(SUM(a.carbono_mg)::numeric, 2) as carbono_total_mg,
    ROUND(AVG(a.carbono_mg)::numeric, 3) as carbono_promedio_mg,
    ROUND(SUM(CASE WHEN a.estado='vivo' THEN a.carbono_mg ELSE 0 END)::numeric, 2) 
        as carbono_vivos_mg,
    MAX(a.fecha_medicion) as ultima_actualizacion
FROM forestal.parcelas p
LEFT JOIN forestal.arboles a ON p.parcela_id = a.parcela_id
GROUP BY p.campus_id;

CREATE INDEX idx_resumen_campus ON forestal.resumen_carbono_campus(campus_id);
```

### Insertar datos desde Python

```python
from sqlalchemy import create_engine
import geopandas as gpd

# Conexión a PostGIS
engine = create_engine(
    'postgresql://usuario:contraseña@localhost:5432/una_geo'
)

# Asumir que arboles_limpios ya tiene biomasa y carbono calculados
# y está en EPSG:5367 (CRTM05)

# Insertar en tabla PostgreSQL
arboles_limpios.to_postgis(
    'arboles',
    engine,
    schema='forestal',
    if_exists='append',
    index=False,
    chunksize=500
)

print("✅ Datos insertados en forestal.arboles")

# Actualizar vista materializada
with engine.connect() as conn:
    conn.execute('REFRESH MATERIALIZED VIEW forestal.resumen_carbono_campus')
    conn.commit()
    print("✅ Vistas actualizadas")
```

---

## 7. CONSULTAS Y ANÁLISIS EN POSTGIS

### Resumen por campus

```sql
SELECT *
FROM forestal.resumen_carbono_campus
ORDER BY carbono_total_mg DESC;
```

**Resultado esperado:**
```
campus_id | num_arboles | carbono_total_mg | carbono_promedio_mg
San Ramón |     1250    |    18,500        |      14.8
Sarapiquí |      890    |    12,300        |      13.8
Perez Zeledón | 456     |     6,200        |      13.6
```

### Árboles con más carbono almacenado

```sql
SELECT 
    arbol_id,
    especie,
    dap_cm,
    altura_m,
    carbono_mg,
    ST_AsText(geometria)
FROM forestal.arboles
WHERE estado = 'vivo'
ORDER BY carbono_mg DESC
LIMIT 10;
```

### Carbono por especie

```sql
SELECT
    especie,
    COUNT(*) as num_arboles,
    ROUND(AVG(dap_cm)::numeric, 1) as dap_promedio,
    ROUND(SUM(carbono_mg)::numeric, 2) as carbono_total_mg
FROM forestal.arboles
WHERE estado = 'vivo'
GROUP BY especie
ORDER BY carbono_total_mg DESC;
```

### Análisis temporal (si hay remedicionales)

```sql
SELECT
    a1.arbol_id,
    a1.especie,
    a1.fecha_medicion as fecha_medicion_1,
    a1.dap_cm as dap_1,
    a1.carbono_mg as carbono_1,
    a2.fecha_medicion as fecha_medicion_2,
    a2.dap_cm as dap_2,
    a2.carbono_mg as carbono_2,
    ROUND(((a2.carbono_mg - a1.carbono_mg) / 
           NULLIF(a1.carbono_mg, 0) * 100)::numeric, 1) as cambio_pct
FROM forestal.arboles a1
JOIN forestal.arboles a2 ON a1.arbol_id = a2.arbol_id 
    AND a2.fecha_medicion > a1.fecha_medicion
WHERE a1.fecha_medicion = (
    SELECT MAX(fecha_medicion) FROM forestal.arboles a3 WHERE a3.arbol_id = a1.arbol_id AND a3.fecha_medicion < a2.fecha_medicion
)
ORDER BY cambio_pct DESC;
```

### Buffer análisis (árboles dentro de 50m)

```sql
SELECT
    a1.arbol_id,
    a1.especie,
    a1.carbono_mg,
    COUNT(a2.arbol_id) as arboles_cercanos_50m,
    ROUND(SUM(a2.carbono_mg)::numeric, 2) as carbono_vecinos_mg
FROM forestal.arboles a1
LEFT JOIN forestal.arboles a2 ON 
    ST_DWithin(a1.geometria, a2.geometria, 50) AND 
    a1.arbol_id != a2.arbol_id
GROUP BY a1.arbol_id, a1.especie, a1.carbono_mg
ORDER BY arboles_cercanos_50m DESC
LIMIT 20;
```

---

## 8. CHECKLIST DE IMPLEMENTACIÓN

- [ ] Survey123 formulario creado y publicado en ArcGIS
- [ ] TDC6 configurado con puntos de control exactos
- [ ] Colectores entrenados en protocolo
- [ ] Prueba piloto (mínimo 100 árboles)
- [ ] Script de validación corriendo sin errores
- [ ] PostGIS schema creado en base de datos UNA
- [ ] Datos insertados correctamente
- [ ] Vistas materializadas actualizándose
- [ ] Reportes de validación documentados
- [ ] Backup de datos en GitHub

---

**Este flujo garantiza datos de alta calidad desde campo hasta análisis profesional.**

