---
name: forest-change-detection
description: Especialista en detección de cambios forestales usando teledetección (deforestación, regeneración, degradación, disturbios). UTILIZA ESTA SKILL SIEMPRE que el usuario mencione cambio de cobertura forestal, deforestación, pérdida de bosque, regeneración, degradación, incendios forestales, tala ilegal, monitoreo temporal, series de tiempo Sentinel/Landsat, análisis de cambio, mapeo de disturbios, o vigilancia de bosques. Proporciona metodologías de cambio de cobertura, índices espectrales (NDVI, NBR, dNBR), detección automática de deforestación, validación de cambios, y workflows cloud-native con Sentinel-2/Landsat.
---

# Detección de Cambios Forestales (Deforestación y Regeneración)

Skill especializada para análisis de cambios en cobertura forestal usando datos de teledetección satelital.

## Propósito

Detectar, cuantificar y mapear cambios forestales:
- **Deforestación** (pérdida de bosque)
- **Regeneración** (ganancia de bosque)
- **Degradación** (pérdida de densidad)
- **Disturbios** (incendios, plagas, vientos)
- **Cambios temporales** (series de tiempo)

## Cuándo usar esta skill

**SIEMPRE activa cuando:**
- Usuario solicita detectar deforestación o cambio de cobertura
- Menciona análisis de cambio temporal (before/after)
- Quiere cuantificar pérdida/ganancia de bosque
- Trabaja con Sentinel-2 o Landsat para monitoreo
- Necesita validar cambios de cobertura
- Analiza incendios, degradación o disturbios forestales
- Mapea áreas de interés para monitoreo

---

## Quick Start

### Índice NDVI para Vegetación

```python
import rasterio
import numpy as np

def calcular_ndvi(raster_path, banda_red=4, banda_nir=8):
    """
    Calcula NDVI (Normalized Difference Vegetation Index)
    para Sentinel-2.
    
    Parámetros:
        banda_red: B04 (red) = 4
        banda_nir: B08 (nir) = 8
    """
    with rasterio.open(raster_path) as src:
        red = src.read(banda_red).astype(float)
        nir = src.read(banda_nir).astype(float)
        
        # NDVI = (NIR - RED) / (NIR + RED)
        ndvi = (nir - red) / (nir + red + 1e-8)
        
        return ndvi, src.profile

# Uso
ndvi, profile = calcular_ndvi('sentinel2_scene.tif')
print(f"NDVI mín: {ndvi.min():.3f}, máx: {ndvi.max():.3f}")
# Valores: -1 a +1 (vegetación densa > 0.6)
```

### Detección de Cambio Binario

```python
def detectar_cambio(ndvi_anterior, ndvi_actual, umbral=0.1):
    """
    Detecta cambio de cobertura forestal comparando NDVI.
    
    Parámetros:
        umbral: cambio mínimo para considerar significativo
    
    Retorna:
        array binario: 1=deforestación, -1=regeneración, 0=sin cambio
    """
    delta_ndvi = ndvi_actual - ndvi_anterior
    
    cambio = np.zeros_like(delta_ndvi)
    cambio[delta_ndvi < -umbral] = 1   # Deforestación
    cambio[delta_ndvi > +umbral] = -1  # Regeneración
    
    return cambio

# Uso
cambio = detectar_cambio(ndvi_2020, ndvi_2023)

area_deforestada_px = (cambio == 1).sum()
area_regenerada_px = (cambio == -1).sum()

print(f"Deforestación: {area_deforestada_px} píxeles")
print(f"Regeneración: {area_regenerada_px} píxeles")
```

---

## Índices Espectrales

### 1. NDVI (Vegetation Index)

```
NDVI = (NIR - RED) / (NIR + RED)

Interpretación:
  < 0.0   : Agua, nieve, roca desnuda
  0.0-0.3 : Pastos, tierras de cultivo
  0.3-0.6 : Vegetación media
  > 0.6   : Bosque denso
```

**Sentinel-2 bands:**
- RED = B04 (bandaatm 4)
- NIR = B08 (banda 8)

### 2. NBR (Burn Ratio) - Para incendios

```
NBR = (NIR - SWIR) / (NIR + SWIR)

Donde:
- NIR = B08 (Sentinel-2)
- SWIR = B12 (Sentinel-2)

dNBR = NBR_pre - NBR_post

Interpretación del dNBR:
  > 0.3   : Quemado severo
  0.1-0.3 : Quemado moderado
  0.0-0.1 : Sin daño
  < 0.0   : Área quemada baja/nula
```

### 3. NDWI (Water Index)

```
NDWI = (GREEN - SWIR) / (GREEN + SWIR)

Sentinel-2:
- GREEN = B03
- SWIR = B11

Útil para detectar inundaciones, cambios en cuerpos de agua.
```

### 4. NDBI (Built-up Index)

```
NDBI = (SWIR - NIR) / (SWIR + NIR)

Detecta cambios urbanos (si hay desarrollo en área forestal).
```

---

## Detección de Deforestación

### Metodología 1: NDVI Threshold Simple

**Mejor para:** Cambios claros, rápido

```python
def deforestacion_ndvi_simple(ndvi_antes, ndvi_despues, umbral=0.2):
    """
    Deforestación = NDVI anterior > 0.6 AND NDVI posterior < 0.4
    """
    bosque_anterior = ndvi_antes > 0.6
    no_bosque_despues = ndvi_despues < 0.4
    
    deforestacion = bosque_anterior & no_bosque_despues
    
    return deforestacion
```

### Metodología 2: Análisis de Cambio Relativo

**Mejor para:** Cambios graduales, degradación

```python
def degradacion_relativa(ndvi_antes, ndvi_despues, pct_umbral=20):
    """
    Degradación = pérdida >20% de NDVI en píxeles boscosos
    """
    bosque = ndvi_antes > 0.6
    
    pct_cambio = ((ndvi_despues - ndvi_antes) / ndvi_antes) * 100
    degradado = pct_cambio < -pct_umbral
    
    return bosque & degradado
```

### Metodología 3: Machine Learning

**Mejor para:** Cambios complejos, múltiples clases

```python
from sklearn.ensemble import RandomForestClassifier
import numpy as np

def cambio_ml(ndvi_antes, ndvi_despues, ndbi_antes, ndbi_despues):
    """
    Clasificación de cambios usando múltiples índices.
    
    Clases:
      0 = Sin cambio
      1 = Deforestación
      2 = Regeneración
      3 = Urbanización
    """
    
    # Crear features
    X = np.stack([
        ndvi_antes, ndvi_despues,
        ndbi_antes, ndbi_despues,
        ndvi_despues - ndvi_antes,  # delta NDVI
        ndbi_despues - ndbi_antes   # delta NDBI
    ], axis=-1)
    
    # Entrenar RF (datos de entrenamiento asumidos)
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    # rf.fit(X_train, y_train)  # Requiere datos etiquetados
    
    # Predecir cambios
    cambios = rf.predict(X)
    
    return cambios
```

---

## Análisis Temporal (Series de Tiempo)

### Tendencia NDVI Anual

```python
import pandas as pd
from scipy import stats

def analisis_temporal_ndvi(fechas, ndvi_valores):
    """
    Analiza tendencia de NDVI a lo largo del tiempo.
    Retorna pendiente, R², significancia.
    """
    
    # Convertir fechas a números (días desde inicio)
    fecha_base = min(fechas)
    dias = [(f - fecha_base).days for f in fechas]
    
    # Regresión lineal
    slope, intercept, r_value, p_value, std_err = stats.linregress(dias, ndvi_valores)
    
    # Tendencia anual
    dias_por_anio = 365
    tendencia_anial = slope * dias_por_anio
    
    return {
        'pendiente_anual': tendencia_anial,
        'r_cuadrado': r_value**2,
        'p_valor': p_value,
        'significancia': 'sí' if p_value < 0.05 else 'no',
        'interpretacion': '📈 Recuperación' if slope > 0 else '📉 Degradación'
    }

# Uso
fechas_s2 = [
    pd.Timestamp('2020-01-15'),
    pd.Timestamp('2021-02-10'),
    pd.Timestamp('2022-03-05'),
    pd.Timestamp('2023-04-20'),
]
ndvi_s2 = [0.62, 0.61, 0.58, 0.55]  # Degradación

resultado = analisis_temporal_ndvi(fechas_s2, ndvi_s2)
print(f"Tendencia: {resultado['pendiente_anual']:.4f}/año ({resultado['interpretacion']})")
```

---

## Validación de Cambios

### Verificación de Campo

```python
def validar_cambio_con_referencia(area_cambio_raster, puntos_referencia_gdf):
    """
    Valida cambios detectados con puntos de referencia
    obtenidos en terreno o visualmente inspeccionados.
    """
    
    from shapely.geometry import box
    
    # Buscar puntos de referencia en área de cambio
    puntos_cambio = gpd.sjoin(
        puntos_referencia_gdf,
        gpd.GeoDataFrame(geometry=[area_cambio_raster]),
        how='inner',
        predicate='within'
    )
    
    # Calcular precisión
    precisión = (puntos_cambio['cambio_verificado'] == True).sum() / len(puntos_cambio)
    
    return {
        'puntos_verificados': len(puntos_cambio),
        'precision': precisión * 100,
        'confianza': '✅ Alta' if precisión > 0.85 else '⚠️ Moderada'
    }
```

### Matriz de Confusión

```python
from sklearn.metrics import confusion_matrix, classification_report

def validar_clasificacion(cambios_detectados, cambios_referencia):
    """
    Compara cambios detectados vs referencia de verdad terrestre.
    """
    
    cm = confusion_matrix(cambios_referencia, cambios_detectados)
    report = classification_report(cambios_referencia, cambios_detectados)
    
    return cm, report
```

---

## Datos Abiertos para Validación

### Productos de Cambio Global

- **GLAD Alerts** (Global Land Analysis & Discovery)
  - Alertas semanales de deforestación
  - Resolución: 30m
  - Acceso: https://glad-forest-monitoring.appspot.com/

- **Global Forest Change** (Hansen et al.)
  - Cambio 2000-2020
  - Resolución: 30m
  - Acceso: https://globalforestwatch.org/

- **Copernicus Change Data** (ESA)
  - Mapas anuales de cambio
  - Resolución: 20-100m
  - Acceso: Copernicus Hub

### Cómo usar GLAD para validación

```python
import rasterio
import requests

# Descargar tile GLAD (ejemplo)
# bbox = (min_lon, min_lat, max_lon, max_lat)

def descargar_glad_alerts(bbox, fecha_inicio, fecha_fin):
    """
    Obtiene alertas GLAD para área de interés.
    """
    url = f"https://glad-forest-monitoring.appspot.com/api/v1/query"
    
    params = {
        'minlon': bbox[0],
        'minlat': bbox[1],
        'maxlon': bbox[2],
        'maxlat': bbox[3],
        'start': fecha_inicio,
        'end': fecha_fin
    }
    
    # API simplificada (ver documentación GLAD completa)
    return requests.get(url, params=params).json()
```

---

## Mapeo de Disturbios Forestales

### Incendios Forestales (Índice NBR)

```python
def mapear_quemadas(ndvi_pre, swir_pre, ndvi_post, swir_post):
    """
    Mapea área quemada usando dNBR (Differenced Normalized Burn Ratio).
    """
    
    # NBR pre-incendio
    nbr_pre = (ndvi_pre - swir_pre) / (ndvi_pre + swir_pre + 1e-8)
    
    # NBR post-incendio
    nbr_post = (ndvi_post - swir_post) / (ndvi_post + swir_post + 1e-8)
    
    # Cambio (dNBR)
    dnbr = nbr_pre - nbr_post
    
    # Clasificar severidad
    quemada = np.zeros_like(dnbr)
    quemada[dnbr > 0.3] = 3   # Severo
    quemada[(dnbr > 0.1) & (dnbr <= 0.3)] = 2  # Moderado
    quemada[(dnbr > 0.05) & (dnbr <= 0.1)] = 1 # Leve
    
    return quemada, dnbr
```

### Plagas (Cambios en Densidad)

```python
def detectar_plagas(ndvi_antes, ndvi_despues):
    """
    Detecta plagas/mortalidad por caída de NDVI
    en bosques que deberían estar sanos.
    """
    
    bosque_sano = ndvi_antes > 0.65
    ndvi_bajo = ndvi_despues < 0.50
    
    afectado_plaga = bosque_sano & ndvi_bajo
    
    return afectado_plaga
```

---

## Cuantificación de Cambios

### Cálculo de Áreas

```python
def cuantificar_cambios(cambio_raster, resolucion_m=10):
    """
    Convierte píxeles de cambio a áreas reales (hectáreas).
    
    Parámetros:
        cambio_raster: array binario (1=cambio, 0=no cambio)
        resolucion_m: resolución del píxel en metros
    """
    
    # Píxeles de cambio
    px_cambio = (cambio_raster == 1).sum()
    
    # Convertir a área
    area_m2 = px_cambio * (resolucion_m ** 2)
    area_ha = area_m2 / 10000
    area_km2 = area_m2 / 1000000
    
    return {
        'pixeles': px_cambio,
        'area_ha': area_ha,
        'area_km2': area_km2,
        'observacion': f'{area_ha:.0f} ha deforestadas' if area_ha > 0 else 'Sin cambio'
    }
```

---

## Best Practices

1. **Usar múltiples índices**
   - NDVI (vegetación)
   - NBR (incendios)
   - NDWI (agua)
   - NDBI (urbanización)

2. **Validar con datos de referencia**
   - Puntos de control en terreno
   - Fotografía aérea/drones
   - Imágenes de alta resolución

3. **Considerar temporalidad**
   - Usar misma época del año (evitar estacionalidad)
   - Mínimo 2-3 años para cambios significativos

4. **Documentar metodología**
   - Índices usados
   - Umbrales aplicados
   - Validación realizada
   - Límites de detección

5. **Mantener trazabilidad**
   - Guardar datos originales
   - Scripts reproducibles (GitHub)
   - Versionamiento de código

---

## Archivos de Referencia

- **[change-detection-methods.md](references/change-detection-methods.md)** — Metodologías detalladas
- **[spectral-indices.md](references/spectral-indices.md)** — 20+ índices espectrales
- **[cloud-workflows.md](references/cloud-workflows.md)** — Sentinel-2/Landsat en la nube
- **[validation-protocols.md](references/validation-protocols.md)** — Protocolos de verificación

---

**Esta skill detecta cambios forestales con precisión y confianza verificable.**

