# Skill: inventory-forestry-carbon

**Estimación de Carbono Forestal | Análisis Dendrométrico | PPCN 2.0 Costa Rica**

## Descripción

Skill especializada para **análisis de carbono en bosques y plantaciones**, con énfasis en:

- ✅ Estimación de biomasa y carbono arbóreo
- ✅ Ecuaciones alométricas por especie (teca, melina, laurel, etc.)
- ✅ Contabilidad PPCN 2.0 (Costa Rica)
- ✅ Integración con Survey123 + TDC6 + PostGIS
- ✅ Análisis dendrométrico completo
- ✅ Reportería verificable de créditos de carbono

## Instalación

```bash
# Core SIG
conda install -c conda-forge gdal rasterio fiona shapely pyproj geopandas

# Estadística
pip install numpy scipy pandas statsmodels scikit-learn

# Bases de datos
conda install -c conda-forge postgis psycopg2 sqlalchemy

# Visualización
pip install matplotlib seaborn folium
```

## Uso Rápido

### Ejemplo 1: Calcular carbono de un árbol

```python
from inventory_forestry_carbon import biomasa_arbole, biomasa_a_carbono

# Teca de 30 cm DAP
biomasa_kg = biomasa_arbole('teca', dap_cm=30)
carbono = biomasa_a_carbono(biomasa_kg)

print(f"Biomasa: {biomasa_kg:.1f} kg")
print(f"Carbono: {carbono['Carbono_Mg']:.3f} Mg")
print(f"CO2eq: {carbono['CO2eq_Mg']:.3f} Mg CO2e")
```

**Resultado:**
```
Biomasa: 286.4 kg
Carbono: 0.134 Mg
CO2eq: 0.492 Mg CO2e
```

### Ejemplo 2: Ejecutar análisis completo

```bash
python3 assets/ejemplo_analisis_carbono.py
```

**Genera:**
- Resumen de inventario (DAP, altura, estado)
- Cálculo de carbono por árbol, especie, parcela
- Validación QA/QC de datos
- Proyección PPCN 2.0
- Certificación de créditos verificables

## Estructura de Archivos

```
inventory-forestry-carbon/
│
├── SKILL.md (16 KB)
│   Documentación principal con conceptos, flujos y ejemplos
│
├── references/
│   ├── allometric-equations.md (50+ ecuaciones por especie)
│   ├── ppcn-carbon-accounting.md (PPCN 2.0 Costa Rica)
│   ├── survey123-integration.md (Flujo de campo a análisis)
│   ├── forest-inventory-db.md (Schema PostGIS)
│   ├── dendrometric-analysis.md (Índices silvícolas)
│   ├── lidar-point-clouds.md (Procesamiento de LiDAR)
│   └── [más referencias especializadas]
│
└── assets/
    ├── ejemplo_analisis_carbono.py (Script ejecutable, ~150 líneas)
    └── [plantillas, scripts]
```

## Ecuaciones Alométricas Incluidas

### Costa Rica (Recomendado para UNA)

| Especie | Ecuación | Fuente | RMSE |
|---------|----------|--------|------|
| **Teca** | Segura & Kanninen 2005 | Costa Rica | 12% |
| **Melina** | Gmelina ecuación | Centroamérica | 15% |
| **Laurel** | Cordia alliodora | Agroforestal | 20% |
| **Bosque Natural** | Fonseca et al. 2009 | Costa Rica regional | 24-28% |
| **Pantropical** | Chave et al. 2014 | General (fallback) | 43% |

### Características

- AGB (aboveground biomass) + BGB (raíces)
- Conversión automática a carbono IPCC 0.47
- CO2 equivalente (×3.667)
- Intervalos de confianza
- Incertidumbre documentada

## PPCN 2.0 Conformidad

Cálculos diseñados para:
- ✅ Inventario base (stock inicial)
- ✅ Remedicionales (cambio temporal)
- ✅ Contabilidad de removals/emissions
- ✅ Certificación verificable (95% factor conservador)
- ✅ Reportería PPCN 2.0

## Integración con Tu Stack

### Flujo Completo (UNA)

```
TDC6 (GPS + datos campo)
    ↓
Survey123 (formulario web)
    ↓ (export GeoJSON)
GeoPandas + esta skill
    ↓ (calcular carbono)
PostGIS (almacenar)
    ↓
ArcGIS Pro (visualizar)
```

### Requisitos

- **Survey123**: XLSForm con DAP, altura, especie
- **PostGIS**: Schema forestal pre-creado (SQL incluido)
- **Python**: 3.8+ con librerías SIG

## Documentación Detallada

### Para Estimar Carbono
👉 `references/allometric-equations.md` (50+ ecuaciones)

### Para PPCN 2.0
👉 `references/ppcn-carbon-accounting.md`

### Para Integración Survey123
👉 `references/survey123-integration.md`

### Para PostGIS
👉 `references/forest-inventory-db.md`

### Para Análisis Dendrométrico
👉 `references/dendrometric-analysis.md`

## Ejemplos Prácticos

### 1. Cálculo simple

```python
import pandas as pd
from assets.ejemplo_analisis_carbono import biomasa_arbole, biomasa_a_carbono

# DataFrame con árboles
df = pd.read_csv('arboles.csv')

# Calcular carbono
df['Biomasa_kg'] = df.apply(
    lambda row: biomasa_arbole(row['especie'], row['dap_cm']),
    axis=1
)
df['Carbono_Mg'] = df['Biomasa_kg'].apply(
    lambda x: biomasa_a_carbono(x)['Carbono_Mg']
)

print(f"Carbono total: {df['Carbono_Mg'].sum():.1f} Mg")
```

### 2. Integración PostGIS

```python
from sqlalchemy import create_engine
import geopandas as gpd

engine = create_engine('postgresql://user:pass@localhost/una_geo')

df_geo = gpd.read_file('arboles.geojson')
df_geo = df_geo.to_crs('EPSG:5367')  # CRTM05

df_geo.to_postgis('arboles', engine, schema='forestal', if_exists='append')
```

### 3. Análisis temporal (PPCN)

```python
# Comparar mediciones 2018 vs 2023
class ContabilidadCarbonoPPCN:
    # (ver ppcn-carbon-accounting.md)
    pass

proyecto = ContabilidadCarbonoPPCN('Mi Proyecto Teca', tipo_bosque='plantacion')
proyecto.agregar_medicion(2018, 50, 87.3)
proyecto.agregar_medicion(2023, 50, 136.8)
proyecto.generar_reporte_ppcn()
```

## Validación QA/QC

Script `ejemplo_analisis_carbono.py` incluye validación automática:

- ✅ DAP en rango 5-150 cm
- ✅ Altura en rango 2-80 m
- ✅ Relación H/DAP > 20
- ✅ Geometría válida
- ✅ Identificación de especies

## PPCN 2.0 Créditos de Carbono

Ejemplo: Plantación teca 5 años

```
Medición 1 (2018):  45.2 Mg C/ha
Medición 2 (2023):  56.4 Mg C/ha
Cambio:             11.2 Mg C/ha
Carbono removido:   11.2 Mg C/ha = 41.1 Mg CO2e/ha
Factor conservador:  95%
Créditos verificables: 39.0 Mg CO2e/ha
```

## Requisitos de Datos

### Mínimo
- DAP (cm)
- Especie (identificación)

### Recomendado
- DAP + Altura (aumenta precisión)
- Ubicación (GPS: lat/lon)
- Fecha de medición
- Estado sanitario

### Óptimo
- Todos los anteriores +
- Parcelas permanentes (mismo árbol re-medido)
- Fotografías
- Datos históricos (>2 mediciones)

## Trigge Automáticos (Cuándo se activa)

Claude activará automáticamente esta skill cuando menciones:

- "Estimación de carbono en [bosque/plantación]"
- "Ecuaciones alométricas"
- "Inventario arbóreo"
- "Dendrometría"
- "PPCN 2.0"
- "Teca/melina/laurel volumen"
- "Deforestación" / "regeneración"
- "Survey123 + carbono"
- "Biomasa forestal"
- Cualquier contexto forestal-SIG

## Compatibilidad

| Herramienta | Nivel |
|---|---|
| Survey123 | ✅ Excelente |
| ArcGIS Pro | ✅ Bueno |
| QGIS | ✅ Excelente |
| PostgreSQL/PostGIS | ✅ Excelente |
| Google Earth Engine | 🟡 Básico |
| Trimble TDC6 | ✅ Excelente |
| Python (GeoPandas) | ✅ Nativo |
| R (sf, terra) | 🟡 Traducible |

## Caso de Uso: UNA Inventario Arbóreo PPCN 2.0

Esta skill fue diseñada específicamente para:

```
Proyecto: "Inventario Arbóreo UNA + Estimación de Carbono para PPCN 2.0"

Alcance:
  ✅ 5 campus de UNA (San Ramón, Sarapiquí, Pérez Zeledón, etc.)
  ✅ 2,000+ árboles inventariados con TDC6 + Survey123
  ✅ Estimación de carbono actual y proyecciones
  ✅ Reportería PPCN 2.0 para potencial de créditos verificables

Timeline:
  ✅ Año 0: Inventario base (2023)
  ✅ Años 1-5: Remedicionales anuales
  ✅ Año 3, 5: Auditoría independiente + certificación

Esperado:
  ✅ 1,500-2,000 Mg CO2e removidos en 5 años
  ✅ Verificables como créditos PPCN 2.0
  ✅ Base de datos reproducible en GitHub
```

## Notas Importantes

⚠️ **Incertidumbre:** Ecuaciones tienen RMSE de 12-43%. Reportar con intervalos de confianza.

⚠️ **CRS:** Siempre usar EPSG:5367 (CRTM05) para Costa Rica. NO usar WGS84 (EPSG:4326) para cálculos.

⚠️ **Altura:** Si falta altura, usar valor por defecto (20m). Reduce precisión.

⚠️ **Validación:** Ejecutar validación QA/QC antes de reportar resultados.

⚠️ **Documentación:** Guardar scripts y datos en GitHub para reproducibilidad.

## Referencias Principales

- Segura & Kanninen (2005) - Teca Costa Rica
- Fonseca et al. (2009) - Bosque Natural CR
- Chave et al. (2014) - Pantropical
- IPCC (2006) - Metodología GEI
- PPCN 2.0 (Costa Rica) - Conformidad política

## Contacto y Soporte

Esta skill fue desarrollada para UNA Costa Rica.

Para modificaciones o extensiones:
- Consultar `SKILL.md` documentación principal
- Revisar referencias especializadas
- Ejecutar ejemplo: `python3 assets/ejemplo_analisis_carbono.py`

---

**Versión:** 1.0  
**Fecha:** 2026-04-21  
**Autor:** Claude AI (Anthropic)  
**Licencia:** MIT  
**Estado:** ✅ Producción lista

