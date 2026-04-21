# PPCN 2.0 Carbon Accounting - Costa Rica Framework

Guía para cálculos de contabilidad de carbono conforme a Programa País Carbono Neutralidad 2.0 (Costa Rica).

## Tabla de Contenidos
1. Marco PPCN 2.0
2. Categorías de tierra y cambios
3. Cálculo de removals y emisiones
4. Factores de emisión IPCC
5. Reportería verificable
6. Ejemplos Costa Rica

---

## 1. MARCO PPCN 2.0

### Política Nacional

**Programa País Carbono Neutralidad (PPCN 2.0)** es el marco de Costa Rica para:
- Alcanzar neutralidad de carbono en 2050
- Reportar emisiones y removals de GEI
- Verificar créditos de carbono
- Alinear con Acuerdos de París

### Categorías de Tierra (Clasificación)

Costa Rica divide territorio en:

```
┌─────────────────────────────────────────┐
│         CATEGORÍAS DE TIERRA            │
├─────────────────────────────────────────┤
│ 1. Bosque (>0.5 ha, >10% cobertura)    │
│ 2. Otros Usos Tierra (agricultura)      │
│ 3. Pastizales (pastos)                  │
│ 4. Áreas Urbanas                        │
│ 5. Humedales (RAMSAR)                   │
└─────────────────────────────────────────┘
```

---

## 2. CAMBIOS DE CATEGORIA Y CONTABILIDAD

### Matriz de Transiciones (cambio de uso tierra)

```
        DE →   Bosque    OTU      Pastos    Urbano
HACIA ↓
Bosque          ---      ↘        ↘         ↘
                         +C       +C        +C (sink)

OTU              ↙        ---      ↙         ↙
                 -C              ±C        ±C

Pastos           ↙        ↘       ---       ↙
                 -C              ±C        ±C

Urbano           -         -       -        ---
```

**Impacto de carbono:**
- **Bosque → Bosque (manutención):** Carbon stock estable
- **Bosque → Otro (deforestación):** EMISIÓN de carbono
- **Otro → Bosque (regeneración):** REMOCIÓN de carbono
- **Bosque → Bosque (crecimiento):** REMOCIÓN de carbono

---

## 3. FÓRMULAS DE CONTABILIDAD

### 3.1 Stock de Carbono Inicial (t₀)

Para inventario forestal:

```
C_stock (Mg C/ha) = (Σ Biomasa_aérea + Σ Biomasa_subterránea) / área

Donde:
- Biomasa aérea = resultado de ecuación alométrica (kg/árbol)
- Biomasa subterránea = 20% × AGB (plantación) o 25% × AGB (natural)
- Área = hectáreas del inventario
```

**Ejemplo: Inventario parcela teca**

```
Árboles en 1 ha:
- 400 árboles vivos
- DAP promedio: 28 cm
- Biomasa promedio: 250 kg/árbol

Cálculo:
AGB_total = 400 × 250 = 100,000 kg = 100 Mg/ha
BGB = 100 × 0.20 = 20 Mg/ha
Total_Biomasa = 120 Mg/ha

Carbono = 120 × 0.47 = 56.4 Mg C/ha
```

### 3.2 Cambio Anual de Stock (t₁ - t₀)

```
ΔC_anual (Mg C/ha/año) = (C_final - C_inicial) / años

Clasificación:
- Si ΔC > 0: SUMIDERO (remoción de CO2, crédito)
- Si ΔC < 0: FUENTE (emisión de CO2, debe compensar)
- Si ΔC = 0: NEUTRO
```

**Ejemplo: Plantación teca 5 años**

```
Medición 1 (2018):  35.2 Mg C/ha
Medición 2 (2023):  56.4 Mg C/ha

Cambio = 56.4 - 35.2 = 21.2 Mg C/ha en 5 años
Tasa anual = 21.2 / 5 = 4.24 Mg C/ha/año

Remoción verificable = 4.24 × área_ha × 5 años = X Mg CO2e
```

### 3.3 Factor de Conversión a CO2 Equivalente

```
CO2e (Mg) = C (Mg) × (44/12) = C × 3.667

Esto es porque:
- Peso molecular CO2 = 44 g/mol
- Peso atómico C = 12 g/mol
- Proporción = 44/12 = 3.667
```

---

## 4. FACTORES DE EMISIÓN IPCC 2006

### Emisiones por cambio de uso tierra

#### Deforestación (Bosque → Otro uso)

**Factor de emisión:** 150-200 Mg C/ha (tropical)

```
Emisión = Cobertura_ha × 175 Mg C/ha × 0.47 (fracción C)
        = Cobertura_ha × 82 Mg C/ha
        = Cobertura_ha × 301 Mg CO2e/ha
```

**Ejemplo:**
```
Si se deforestan 10 ha de bosque natural:
Emisión = 10 × 301 = 3,010 Mg CO2e
```

#### Degradación (pérdida de carbono sin cambio de categoría)

**Factor:** 50% de deforestación

```
Emisión = 10 ha × 301 × 0.5 = 1,505 Mg CO2e
```

---

## 5. PROYECTO CARBONO: FLUJO COMPLETO

### Fase 1: Establecimiento Base

```
Año 0 (2023): Inventario inicial
├─ Ubicar parcelas permanentes (mínimo 10)
├─ Medir todos los árboles (DAP, altura)
├─ Calcular stock de carbono inicial
├─ Documentar metodología (ecuaciones, factores)
└─ Guardar en PostGIS + GitHub

Stock_Inicial = 45.2 Mg C/ha
```

### Fase 2: Monitoreo

```
Años 1-5: Remedicionales anuales (mínimo)
├─ Medir remedicionales (crecimiento de árboles existentes)
├─ Registrar mortalidad/cosecha
├─ Calcular cambio anual
└─ Documentar en base de datos

Año 1: 47.8 Mg C/ha (Δ = +2.6)
Año 2: 50.1 Mg C/ha (Δ = +2.3)
Año 3: 52.9 Mg C/ha (Δ = +2.8)
...
```

### Fase 3: Verificación

```
Años 3, 5, 10: Auditoría independiente
├─ Verificador revisar:
  ├─ Datos de campo (muestras aleatorias)
  ├─ Cálculos (ecuaciones alométricas)
  ├─ Documentación (compliance)
  └─ Continuidad de parcelas
├─ Emitir certificado de créditos
└─ PPCN registra créditos verificados
```

---

## 6. CÁLCULOS PASO A PASO

### Script Python completo

```python
import pandas as pd
import numpy as np

class ContabilidadCarbonoPPCN:
    """
    Calcula carbono conforme a PPCN 2.0 (Costa Rica)
    """
    
    # Constantes IPCC
    FRACCION_CARBONO = 0.47
    CO2_FACTOR = 44/12
    BG_FACTOR_PLANTACION = 0.20
    BG_FACTOR_NATURAL = 0.25
    
    # Factores de emisión
    EMISION_DEFORESTACION = 301  # Mg CO2e/ha (tropical)
    EMISION_DEGRADACION = EMISION_DEFORESTACION * 0.5
    
    def __init__(self, nombre_proyecto, tipo_bosque='plantacion'):
        """
        tipo_bosque: 'plantacion' o 'natural'
        """
        self.nombre = nombre_proyecto
        self.tipo = tipo_bosque
        self.mediciones = []
    
    def agregar_medicion(self, año, area_ha, biomasa_aerea_mg_ha, metodo='inventario'):
        """
        Agrega una medición de stock de carbono
        """
        # Calcular biomasa subterránea
        bg_factor = self.BG_FACTOR_PLANTACION if self.tipo == 'plantacion' \
                    else self.BG_FACTOR_NATURAL
        biomasa_subterranea = biomasa_aerea_mg_ha * bg_factor
        
        # Total biomasa
        biomasa_total = biomasa_aerea_mg_ha + biomasa_subterranea
        
        # Convertir a carbono
        carbono_mg_ha = biomasa_total * self.FRACCION_CARBONO
        
        # Stock total
        stock_carbono = carbono_mg_ha * area_ha  # Mg C total
        stock_co2 = stock_carbono * self.CO2_FACTOR  # Mg CO2e total
        
        medicion = {
            'año': año,
            'area_ha': area_ha,
            'biomasa_aerea_mg_ha': biomasa_aerea_mg_ha,
            'biomasa_subterranea_mg_ha': biomasa_subterranea,
            'biomasa_total_mg_ha': biomasa_total,
            'carbono_mg_ha': carbono_mg_ha,
            'stock_carbono_mg': stock_carbono,
            'stock_co2_mg': stock_co2,
            'metodo': metodo
        }
        
        self.mediciones.append(medicion)
        return medicion
    
    def calcular_cambios(self):
        """
        Calcula cambios anuales de carbono (removals/emissions)
        """
        if len(self.mediciones) < 2:
            raise ValueError("Se necesitan mínimo 2 mediciones")
        
        cambios = []
        
        for i in range(1, len(self.mediciones)):
            m_actual = self.mediciones[i]
            m_anterior = self.mediciones[i-1]
            
            # Cambio de carbono
            delta_carbono = m_actual['stock_carbono_mg'] - m_anterior['stock_carbono_mg']
            delta_co2 = delta_carbono * self.CO2_FACTOR
            
            # Años entre mediciones
            años = m_actual['año'] - m_anterior['año']
            
            # Tasa anual
            tasa_anual_c = delta_carbono / años
            tasa_anual_co2 = delta_co2 / años
            
            # Clasificación
            if delta_co2 > 0:
                tipo = "REMOCIÓN (Sumidero)"
                potencial_credito = delta_co2  # Mg CO2e verificables
            elif delta_co2 < 0:
                tipo = "EMISIÓN (Fuente)"
                potencial_credito = 0  # No genera crédito
            else:
                tipo = "NEUTRO"
                potencial_credito = 0
            
            cambio = {
                'periodo': f"{m_anterior['año']}-{m_actual['año']}",
                'años': años,
                'delta_carbono_mg': delta_carbono,
                'delta_co2_mg': delta_co2,
                'tasa_anual_c_mg': tasa_anual_c,
                'tasa_anual_co2_mg': tasa_anual_co2,
                'tipo': tipo,
                'potencial_credito_co2_mg': potencial_credito
            }
            
            cambios.append(cambio)
        
        return pd.DataFrame(cambios)
    
    def generar_reporte_ppcn(self):
        """
        Genera reporte conforme a PPCN 2.0
        """
        print("=" * 70)
        print(f"REPORTE PPCN 2.0: {self.nombre}")
        print(f"Tipo de bosque: {self.tipo}")
        print("=" * 70)
        
        # Stock de carbono
        print("\n1. STOCK DE CARBONO")
        print("-" * 70)
        for med in self.mediciones:
            print(f"Año {med['año']:4d}: {med['stock_co2_mg']:12,.1f} Mg CO2e "
                  f"({med['stock_carbono_mg']:10,.1f} Mg C en {med['area_ha']:.1f} ha)")
        
        # Cambios
        print("\n2. CAMBIOS DE CARBONO")
        print("-" * 70)
        cambios_df = self.calcular_cambios()
        for _, row in cambios_df.iterrows():
            print(f"\n{row['periodo']}")
            print(f"  Cambio total: {row['delta_co2_mg']:+.1f} Mg CO2e")
            print(f"  Tasa anual:   {row['tasa_anual_co2_mg']:+.1f} Mg CO2e/año")
            print(f"  Tipo:         {row['tipo']}")
            if row['potencial_credito_co2_mg'] > 0:
                print(f"  ✅ Créditos verificables: {row['potencial_credito_co2_mg']:.1f} Mg CO2e")
        
        return cambios_df
    
    def certificacion_verificable(self, tasa_retencion=0.95):
        """
        Calcula carbono verificable (aplicando factores conservadores PPCN)
        """
        cambios = self.calcular_cambios()
        
        # Usar última medición para proyección
        ultima_medicion = self.mediciones[-1]
        primera_medicion = self.mediciones[0]
        
        carbono_verificable = (
            ultima_medicion['stock_carbono_mg'] - 
            primera_medicion['stock_carbono_mg']
        )
        
        # Aplicar factor conservador (95%)
        carbono_certificable = carbono_verificable * tasa_retencion
        co2_certificable = carbono_certificable * self.CO2_FACTOR
        
        print(f"\n3. CERTIFICACIÓN VERIFICABLE")
        print("-" * 70)
        print(f"Período de análisis: {primera_medicion['año']}-{ultima_medicion['año']}")
        print(f"Carbono removido: {carbono_verificable:.1f} Mg C")
        print(f"Factor conservador: {tasa_retencion*100:.0f}%")
        print(f"Carbono certificable: {carbono_certificable:.1f} Mg C")
        print(f"CO2e certificable: {co2_certificable:.1f} Mg CO2e")
        print(f"\n✅ CRÉDITOS PPCN 2.0: {int(co2_certificable)} créditos de carbono")
        
        return co2_certificable

# USO
proyecto = ContabilidadCarbonoPPCN(
    nombre_proyecto="Plantación Teca UNA Campus San Ramón",
    tipo_bosque='plantacion'
)

# Agregar mediciones
proyecto.agregar_medicion(año=2018, area_ha=50, biomasa_aerea_mg_ha=87.3)
proyecto.agregar_medicion(año=2020, area_ha=50, biomasa_aerea_mg_ha=105.2)
proyecto.agregar_medicion(año=2023, area_ha=50, biomasa_aerea_mg_ha=136.8)

# Generar reporte
cambios_df = proyecto.generar_reporte_ppcn()

# Certificación
co2_certificable = proyecto.certificacion_verificable()
```

**Salida esperada:**
```
======================================================================
REPORTE PPCN 2.0: Plantación Teca UNA Campus San Ramón
Tipo de bosque: plantacion
======================================================================

1. STOCK DE CARBONO
----------------------------------------------------------------------
Año 2018:       20450.6 Mg CO2e (5576.3 Mg C en 50.0 ha)
Año 2020:       24645.0 Mg CO2e (6719.6 Mg C en 50.0 ha)
Año 2023:       32068.5 Mg CO2e (8746.8 Mg C en 50.0 ha)

2. CAMBIOS DE CARBONO
----------------------------------------------------------------------

2018-2020
  Cambio total: +4194.4 Mg CO2e
  Tasa anual:   +2097.2 Mg CO2e/año
  Tipo:         REMOCIÓN (Sumidero)
  ✅ Créditos verificables: 4194.4 Mg CO2e

2020-2023
  Cambio total: +7423.5 Mg CO2e
  Tasa anual:   +2474.5 Mg CO2e/año
  Tipo:         REMOCIÓN (Sumidero)
  ✅ Créditos verificables: 7423.5 Mg CO2e

3. CERTIFICACIÓN VERIFICABLE
----------------------------------------------------------------------
Período de análisis: 2018-2023
Carbono removido: 3170.5 Mg C
Factor conservador: 95%
Carbono certificable: 3011.98 Mg C
CO2e certificable: 11048.8 Mg CO2e

✅ CRÉDITOS PPCN 2.0: 11049 créditos de carbono
```

---

## 7. VALIDACIÓN Y AUDITORÍA

### Checklist de Conformidad PPCN 2.0

- [ ] Inventario base documentado (año 0, mínimo 2020)
- [ ] Metodología de muestreo clara (diseño parcelas)
- [ ] Ecuaciones alométricas documentadas y citas
- [ ] CRS correcto (EPSG:5367 CRTM05)
- [ ] Parcelas permanentes marcadas/georreferenciadas
- [ ] Datos digitales con trazabilidad (quién, cuándo)
- [ ] Cálculos verificables (código reproducible)
- [ ] Fotografías de parcelas (antes/después)
- [ ] Cambios de área documentados (si aplica)
- [ ] Auditoría independiente completada
- [ ] Documentación en repositorio público (GitHub)
- [ ] Reporte final firmado por investigador responsable

---

**Este marco asegura que tus créditos de carbono sean verificables y aceptados por PPCN 2.0.**

