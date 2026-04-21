---
name: inventory-forestry-carbon
description: Especialista en estimación de carbono forestal, inventario arbóreo, análisis dendrométrico y contabilidad de emisiones. UTILIZA ESTA SKILL SIEMPRE que el usuario mencione carbono en bosques, estimación de biomasa, inventario arbóreo, ecuaciones alométricas, teca/melina/especies forestales, cálculos dendrométricos, PPCN 2.0, deforestación, regeneración forestal, o análisis de crecimientos. Proporciona ecuaciones de carbono (Chave, Segura, Fonseca, IPCC), cálculos automatizados de biomasa aérea/subterránea, contabilidad de carbono PPCN 2.0, y workflows de análisis desde datos de campo (Survey123, TDC6) hasta reportes de carbono verificados.
---

# Inventario Forestal y Estimación de Carbono

Skill especializada para estimación de carbono en bosques y plantaciones, análisis dendrométrico completo, e integración con inventarios de campo.

## Propósito

Esta skill proporciona un flujo completo para:
- Estimar carbono en ecosistemas forestales (natural y plantaciones)
- Realizar análisis dendrométrico (volumen, biomasa, crecimiento)
- Contabilizar carbono según PPCN 2.0 (Costa Rica)
- Integrar datos de campo (Survey123, TDC6) con cálculos de carbono
- Validar resultados con ecuaciones alométricas especializadas
- Generar reportes de carbono verificables

## Cuándo usar esta skill

**SIEMPRE activa cuando:**
- Usuario solicita estimar carbono/biomasa en bosque o plantación
- Menciona ecuaciones alométricas (Chave, Segura, Fonseca)
- Quiere calcular volumen o biomasa arbórea
- Trabaja con inventario de campo (Survey123, TDC6)
- Necesita contabilidad PPCN 2.0 o carbono verificado
- Analiza deforestación, regeneración o cambio de cobertura
- Diseña base de datos forestal
- Valida datos dendrométricos

---

## Instalación

```bash
# Core SIG (si no tiene GeoMaster)
conda install -c conda-forge gdal rasterio fiona shapely pyproj geopandas

# Estadística y análisis
pip install numpy scipy pandas statsmodels scikit-learn

# Bases de datos
conda install -c conda-forge postgis psycopg2 sqlalchemy

# Visualización
pip install matplotlib seaborn folium

# Específico forestal (opcional)
pip install open3d laspy  # Si procesa LiDAR
```

---

## Conceptos Fundamentales

### Carbono en Bosques

**Componentes:**
1. **Biomasa aérea** (AG) - tronco, ramas, follaje
2. **Biomasa subterránea** (BG) - raíces (típicamente 20-30% de AG)
3. **Necromasa** - madera muerta en pie y caída
4. **Materia orgánica del suelo** - hojarasca, humus

**Conversión a carbono:**
```
Carbono = Biomasa (kg materia seca) × 0.47 (fracción IPCC 2006)
```

### Ecuaciones Alométricas por Dominio

#### Pantropical (Chave et al. 2014) - GENERAL

```
Biomasa (kg) = 0.0673 × (ρ × DAP² × H)^0.976
```

Donde:
- ρ (rho) = densidad de madera (kg/m³)
- DAP = diámetro a la altura del pecho (cm)
- H = altura total (m)

**Aplicable a:** Bosque tropical natural, cualquier especie

**Limitación:** Requiere altura. Si solo tienes DAP, usar modelo sin altura.

#### Teca (Segura & Kanninen 2005) - COSTA RICA

```
ln(Biomasa) = -1.3676 + 2.0994 × ln(DAP)
```

O directo en kg:
```
Biomasa (kg) = 0.2524 × DAP^2.0994
```

**Aplicable a:** Plantaciones de teca en Costa Rica  
**Validado en:** 60+ parcelas de UNA, CATIE, ONF

#### Melina (Gmelina arborea)

```
Biomasa (kg) = 0.2089 × DAP^2.1089
```

**Aplicable a:** Plantaciones de melina (Centroamérica)

#### Laurel (Cordia alliodora)

```
Biomasa (kg) = 0.1898 × DAP^2.3846
```

**Aplicable a:** Sistemas agroforestales, laurel mixto

#### Costa Rica Regional (Fonseca et al. 2009)

```
ln(Biomasa) = a + b × ln(DAP) + c × ln(H)
```

Coeficientes varían por región y tipo de bosque.

---

## Flujo de Análisis

### Paso 1: Ingesta de Datos

**De Survey123:**
```python
import geopandas as gpd
import pandas as pd

# Leer datos descargados de Survey123
arboles = gpd.read_file('survey123_export.geojson')
print(arboles.columns)
# Esperado: ['geometry', 'DAP_cm', 'Altura_m', 'especie', 'estado', ...]
```

**De TDC6 (Trimble):**
```python
# TDC6 exporta como shapefile o GeoJSON
arboles_tdc = gpd.read_file('tdc6_points.shp')
# Convertir CRS si es necesario
arboles_tdc = arboles_tdc.to_crs('EPSG:5367')  # CRTM05 (Costa Rica)
```

### Paso 2: Validación de Datos

```python
# Validación básica
print("Árboles con DAP válido:", len(arboles[arboles['DAP_cm'] > 0]))
print("Árboles con altura válida:", len(arboles[arboles['Altura_m'] > 0]))
print("Geometría válida:", arboles.geometry.is_valid.sum())

# Eliminar datos inválidos
arboles_validos = arboles[
    (arboles['DAP_cm'] > 0) & 
    (arboles['Altura_m'] > 0) &
    (arboles.geometry.is_valid)
]

print(f"Árboles para análisis: {len(arboles_validos)}/{len(arboles)}")
```

### Paso 3: Seleccionar Ecuación Alométrica

**TABLA DE DECISIÓN:**

| Especie | Ecuación | DAP+H | DAP-only | Referencia |
|---------|----------|-------|----------|-----------|
| **Teca** | Segura 2005 | ✅ | ✅ | Costa Rica validado |
| **Melina** | Gmelina | ✅ | ✅ | Centroamérica |
| **Laurel** | Cordia | ✅ | ✅ | Agroforestería |
| **Otras TR** | Chave 2014 | ✅ | - | Pantropical genérico |
| **Bosque NaturaL** | Fonseca 2009 | ✅ | - | Costa Rica regional |

### Paso 4: Calcular Biomasa

```python
def biomasa_arbole(especie, dap_cm, altura_m=None, rho=500):
    """
    Calcula biomasa aérea según ecuación por especie.
    
    Parámetros:
        especie: 'teca', 'melina', 'laurel', 'otro'
        dap_cm: Diámetro a altura del pecho (cm)
        altura_m: Altura total (m), opcional para teca
        rho: Densidad de madera (kg/m³)
    
    Retorna: Biomasa en kg materia seca
    """
    if especie.lower() == 'teca':
        # Segura & Kanninen 2005
        return 0.2524 * (dap_cm ** 2.0994)
    
    elif especie.lower() == 'melina':
        # Gmelina arborea
        return 0.2089 * (dap_cm ** 2.1089)
    
    elif especie.lower() == 'laurel':
        # Cordia alliodora
        return 0.1898 * (dap_cm ** 2.3846)
    
    else:  # Pantropical Chave 2014
        if altura_m is None:
            raise ValueError("Altura requerida para ecuación Chave (especies genéricas)")
        dap_m = dap_cm / 100
        return 0.0673 * (rho * (dap_m**2) * altura_m) ** 0.976

# Aplicar a GeoDataFrame
arboles_validos['Biomasa_kg'] = arboles_validos.apply(
    lambda row: biomasa_arbole(
        row['especie'], 
        row['DAP_cm'], 
        row['Altura_m'] if 'Altura_m' in row else None
    ),
    axis=1
)
```

### Paso 5: Convertir a Carbono

```python
def biomasa_to_carbono(biomasa_kg, fraccion_c=0.47):
    """
    Convierte biomasa a carbono según IPCC 2006.
    
    Parámetros:
        biomasa_kg: Biomasa en kg materia seca
        fraccion_c: Fracción de carbono (default 0.47 para bosques tropicales)
    
    Retorna: Carbono en Mg (toneladas métricas) y tCO2e
    """
    carbono_kg = biomasa_kg * fraccion_c
    carbono_mg = carbono_kg / 1000  # kg → Mg
    
    # CO2 equivalente (molecular weight 44/12)
    co2_eq_mg = carbono_mg * (44 / 12)
    
    return {
        'Carbono_kg': carbono_kg,
        'Carbono_Mg': carbono_mg,
        'CO2eq_Mg': co2_eq_mg
    }

# Aplicar
carbono_dict = arboles_validos['Biomasa_kg'].apply(biomasa_to_carbono)
arboles_validos[['Carbono_kg', 'Carbono_Mg', 'CO2eq_Mg']] = pd.DataFrame(
    carbono_dict.tolist(), 
    index=arboles_validos.index
)
```

### Paso 6: Análisis y Reportería

```python
# Resumen total
print("=" * 60)
print("INVENTARIO ARBÓREO - RESUMEN DE CARBONO")
print("=" * 60)
print(f"Número de árboles: {len(arboles_validos)}")
print(f"Biomasa total: {arboles_validos['Biomasa_kg'].sum():,.0f} kg")
print(f"Carbono total: {arboles_validos['Carbono_Mg'].sum():,.2f} Mg")
print(f"CO2 equivalente: {arboles_validos['CO2eq_Mg'].sum():,.2f} Mg CO2e")

# Por especie
resumen_especie = arboles_validos.groupby('especie').agg({
    'Biomasa_kg': 'sum',
    'Carbono_Mg': 'sum',
    'CO2eq_Mg': 'sum',
    'DAP_cm': ['count', 'mean']
}).round(2)

print("\nPor especie:")
print(resumen_especie)

# Por campus (si aplica)
if 'campus' in arboles_validos.columns:
    resumen_campus = arboles_validos.groupby('campus').agg({
        'Carbono_Mg': 'sum',
        'DAP_cm': 'count'
    }).round(2)
    print("\nPor campus:")
    print(resumen_campus)
```

---

## Incertidumbre y Validación

### Incertidumbre de Ecuaciones

Cada ecuación alométrica tiene incertidumbre (RMSE):

```python
def carbono_con_intervalo(biomasa_kg, ecuacion='chave', rho=500):
    """
    Calcula carbono con intervalo de confianza (95%).
    
    RMSE por ecuación (literatura):
    - Chave 2014: RMSE ~43% (muy variado)
    - Segura 2005 (teca): RMSE ~12%
    - Fonseca 2009 (CR): RMSE ~25%
    """
    
    carbono_mg = biomasa_kg * 0.47 / 1000
    
    rmse_pct = {
        'chave': 0.43,
        'segura': 0.12,
        'fonseca': 0.25
    }
    
    rmse = rmse_pct.get(ecuacion, 0.25)
    
    # Intervalo 95% (±1.96 × RMSE)
    carbono_min = carbono_mg * (1 - 1.96 * rmse)
    carbono_max = carbono_mg * (1 + 1.96 * rmse)
    
    return {
        'Carbono_Mg': carbono_mg,
        'IC_inf': max(carbono_min, 0),  # No negativo
        'IC_sup': carbono_max,
        'RMSE_pct': rmse * 100
    }

# Ejemplo
resultado = carbono_con_intervalo(500, ecuacion='segura')
print(f"Carbono: {resultado['Carbono_Mg']:.3f} Mg")
print(f"Intervalo 95%: [{resultado['IC_inf']:.3f}, {resultado['IC_sup']:.3f}]")
print(f"Incertidumbre: ±{resultado['RMSE_pct']:.1f}%")
```

### Validación de Campo

```python
def validar_inventario(arboles_gdf):
    """
    Checklist QA/QC para datos de inventario.
    Retorna lista de problemas encontrados.
    """
    problemas = []
    
    # 1. DAP fuera de rango esperado
    dap_bajo = (arboles_gdf['DAP_cm'] < 5)
    if dap_bajo.sum() > 0:
        problemas.append(f"⚠️ {dap_bajo.sum()} árboles con DAP < 5 cm (juveniles?)")
    
    dap_alto = (arboles_gdf['DAP_cm'] > 150)
    if dap_alto.sum() > 0:
        problemas.append(f"⚠️ {dap_alto.sum()} árboles con DAP > 150 cm (verificar)")
    
    # 2. Altura inconsistente
    if 'Altura_m' in arboles_gdf.columns:
        ratio_h_dap = arboles_gdf['Altura_m'] / (arboles_gdf['DAP_cm'] / 100)
        ratio_bajo = (ratio_h_dap < 20)
        if ratio_bajo.sum() > 0:
            problemas.append(f"⚠️ {ratio_bajo.sum()} árboles con H/DAP < 20 (revisar altura)")
    
    # 3. Duplicados espaciales
    duplicates = arboles_gdf.geometry.duplicated().sum()
    if duplicates > 0:
        problemas.append(f"⚠️ {duplicates} árboles en misma ubicación")
    
    # 4. Geometría inválida
    invalidos = (~arboles_gdf.geometry.is_valid).sum()
    if invalidos > 0:
        problemas.append(f"⚠️ {invalidos} geometrías inválidas")
    
    # 5. Especies sin clasificar
    if 'especie' in arboles_gdf.columns:
        sin_especie = arboles_gdf['especie'].isna().sum()
        if sin_especie > 0:
            problemas.append(f"⚠️ {sin_especie} árboles sin especie")
    
    if not problemas:
        problemas.append("✅ Inventario validado correctamente")
    
    return problemas

# Usar
for problema in validar_inventario(arboles_validos):
    print(problema)
```

---

## Integración con PostgreSQL/PostGIS

```python
from sqlalchemy import create_engine

# Conexión a base de datos UNA
engine = create_engine('postgresql://user:password@localhost:5432/una_geo')

# Guardar resultados
arboles_validos_crtm = arboles_validos.to_crs('EPSG:5367')  # CRTM05 Costa Rica

arboles_validos_crtm.to_postgis(
    'arboles_con_carbono',
    engine,
    schema='forestal',
    if_exists='replace',
    index=False,
    chunksize=1000
)

print("✅ Datos guardados en PostGIS forestal.arboles_con_carbono")

# Consulta de resumen (SQL desde Python)
resumen_sql = """
SELECT 
    COUNT(*) as num_arboles,
    ROUND(SUM(carbono_mg)::numeric, 2) as carbono_total_mg,
    ROUND(AVG(carbono_mg)::numeric, 3) as carbono_promedio_mg,
    ROUND(SUM(co2_eq_mg)::numeric, 2) as co2_equivalente_mg
FROM forestal.arboles_con_carbono
WHERE estado = 'vivo'
"""

import pandas as pd
resultado = pd.read_sql(resumen_sql, engine)
print(resultado)
```

---

## Contabilidad PPCN 2.0 (Costa Rica)

```python
def contabilidad_carbono_ppcn(
    carbono_inicial_mg,
    carbono_final_mg,
    periodo_anos,
    categoria_tierra='Bosque'
):
    """
    Calcula cambios de carbono según PPCN 2.0.
    
    Parámetros:
        carbono_inicial_mg: Stock inicial (Mg C)
        carbono_final_mg: Stock final (Mg C)
        periodo_anos: Años entre mediciones
        categoria_tierra: 'Bosque', 'Deforestación', 'Regeneración'
    
    Retorna: Diccionario con cambios y removals/emissions
    """
    cambio_carbono = carbono_final_mg - carbono_inicial_mg
    cambio_anual = cambio_carbono / periodo_anos
    
    # CO2 equivalente (IPCC)
    cambio_co2 = cambio_carbono * (44 / 12)
    cambio_co2_anual = cambio_co2 / periodo_anos
    
    # Clasificación (PPCN 2.0)
    if cambio_carbono > 0:
        tipo = "REMOVAL"  # Sumidero de carbono
        verificacion = "✅ Remoción de CO2 verificable"
    elif cambio_carbono < 0:
        tipo = "EMISSION"  # Fuente de carbono
        verificacion = "⚠️ Emisión de CO2 (requiere compensación)"
    else:
        tipo = "NEUTRAL"
        verificacion = "Stock sin cambio"
    
    return {
        'Categoria': categoria_tierra,
        'Tipo': tipo,
        'Cambio_C_Mg': round(cambio_carbono, 2),
        'Cambio_anual_C_Mg': round(cambio_anual, 3),
        'Cambio_CO2_Mg': round(cambio_co2, 2),
        'Cambio_anual_CO2_Mg': round(cambio_co2_anual, 3),
        'Verificacion': verificacion
    }

# Ejemplo: Plantación teca con crecimiento
resultado_ppcn = contabilidad_carbono_ppcn(
    carbono_inicial_mg=150,
    carbono_final_mg=220,
    periodo_anos=5,
    categoria_tierra='Teca'
)

for clave, valor in resultado_ppcn.items():
    print(f"{clave}: {valor}")
```

---

## Mejores Prácticas

1. **Siempre validar CRS** antes de análisis espacial
   ```python
   assert arboles.crs == 'EPSG:5367', "Debe usar CRTM05 para Costa Rica"
   ```

2. **Usar ecuaciones Costa Rica** para datos CR
   - Segura 2005 para teca (más preciso)
   - Fonseca 2009 para bosque natural
   - Chave 2014 solo si no hay opción local

3. **Documentar incertidumbre** en reportes
   - Incluir intervalos de confianza (±%)
   - Citar ecuaciones y RMSE

4. **Mantener trazabilidad**
   - Quién, cuándo, qué ecuación, qué versión de datos
   - Versionamiento en GitHub

5. **Validar campo vs. escritorio**
   - Relaciones H/DAP esperadas
   - Outliers requieren revisión manual

---

## Archivos de Referencia

Para detalles técnicos, consultar:
- **[allometric-equations.md](references/allometric-equations.md)** — 50+ ecuaciones por especie
- **[carbon-estimation.md](references/carbon-estimation.md)** — Metodología IPCC
- **[dendrometric-analysis.md](references/dendrometric-analysis.md)** — Índices silvícolas
- **[forest-inventory-db.md](references/forest-inventory-db.md)** — Schema PostGIS
- **[survey123-integration.md](references/survey123-integration.md)** — Flujo TDC6 → análisis
- **[ppcn-carbon-accounting.md](references/ppcn-carbon-accounting.md)** — PPCN 2.0 reporting
- **[code-examples-forestry.md](references/code-examples-forestry.md)** — 200+ ejemplos compilables

---

**Esta skill es el corazón del análisis forestal. Úsala junto con GeoMaster para análisis espacial completo.**

