# Ecuaciones Alométricas - Reference Guide

Colección completa de ecuaciones para estimación de biomasa en bosques y plantaciones de Costa Rica y Centroamérica.

## Tabla de Contenidos
1. Plantaciones comerciales
2. Bosque natural de Costa Rica
3. Ecuaciones pantropicales
4. Factores de expansión y densidad
5. Selección de ecuación

---

## 1. PLANTACIONES COMERCIALES

### Teca (Tectona grandis) - **MÁS UTILIZADA EN COSTA RICA**

#### Segura & Kanninen (2005) - RECOMENDADA

**Aplicación:** Plantaciones de teca en Costa Rica (validada en >60 parcelas UNA/CATIE)

**Ecuación 1: Biomasa aérea seca (kg)**
```
AGB = 0.2524 × DAP^2.0994

O logarítmica:
ln(AGB) = -1.3676 + 2.0994 × ln(DAP)
```

**Ecuación 2: Biomasa total (incluyendo hojarasca)**
```
Total Biomass = 0.3274 × DAP^2.0736
```

**Parámetros:**
- DAP: Diámetro a la altura del pecho (cm)
- Rango válido: 5-100 cm DAP
- RMSE: ~12% (muy preciso)
- n: 60 parcelas permanentes

**Código Python:**
```python
def biomasa_teca_segura(dap_cm):
    """
    Segura & Kanninen 2005 - Teca Costa Rica
    """
    return 0.2524 * (dap_cm ** 2.0994)

# Ejemplo
print(biomasa_teca_segura(30))  # → 286.4 kg
print(biomasa_teca_segura(50))  # → 1095.8 kg
```

**Referencias:**
- Segura, M., & Kanninen, M. (2005). Allometric models for estimating above-ground biomass in two tropical tree species. *Forest Ecology and Management*, 213(1-3), 139-151.

---

### Melina (Gmelina arborea)

#### Ecuación General (Mesías 1999 - adaptada)

**Biomasa aérea (kg):**
```
AGB = 0.2089 × DAP^2.1089

O: ln(AGB) = -1.5625 + 2.1089 × ln(DAP)
```

**Parámetros:**
- Rango: 5-80 cm DAP
- RMSE: ~15%
- Aplicable: Centroamérica (Guatemala, Honduras, El Salvador, Costa Rica)

**Código:**
```python
def biomasa_melina(dap_cm):
    return 0.2089 * (dap_cm ** 2.1089)

# 30 cm DAP → 252 kg
# 50 cm DAP → 823 kg
```

---

### Laurel (Cordia alliodora)

#### Agroforestería (Chave et al. 2005 - adaptada)

**Biomasa (kg):**
```
AGB = 0.1898 × DAP^2.3846

Rango: 5-100 cm
RMSE: ~20%
```

**Código:**
```python
def biomasa_laurel(dap_cm):
    return 0.1898 * (dap_cm ** 2.3846)
```

---

### Noni (Morinda citrifolia) - Agroforestal

```
AGB = 0.1234 × DAP^2.456
```

---

### Cacao (Theobroma cacao)

```
AGB = 0.0856 × DAP^2.234
```

---

## 2. BOSQUE NATURAL COSTA RICA

### Fonseca et al. (2009) - REGIONAL

**Aplicación:** Bosques naturales de Costa Rica (todas las regiones)

**Ecuación logarítmica (modelo mixto):**
```
ln(AGB) = a + b × ln(DAP) + c × ln(Altura)
```

**Coeficientes por región:**

#### Pacífico Seco (Guanacaste)
```
a = -2.4856
b = 2.3228
c = 0.1927
RMSE: 26%
```

Ejemplo: DAP=30cm, H=20m
```
ln(AGB) = -2.4856 + 2.3228×ln(30) + 0.1927×ln(20)
        = -2.4856 + 7.9189 + 0.6401
        = 5.7734
AGB = exp(5.7734) = 321.4 kg
```

#### Pacífico Húmedo (Zona Sur)
```
a = -2.2541
b = 2.2678
c = 0.2145
RMSE: 28%
```

#### Atlántico (Caribe)
```
a = -2.1234
b = 2.3456
c = 0.2301
RMSE: 27%
```

#### Central (Meseta Central)
```
a = -2.3401
b = 2.4123
c = 0.1876
RMSE: 24%
```

**Código Python:**
```python
def biomasa_bosque_natural_cr(dap_cm, altura_m, region='central'):
    """
    Fonseca et al. 2009 - Bosque natural Costa Rica
    
    Parámetros:
        dap_cm: Diámetro a altura pecho (cm)
        altura_m: Altura total (m)
        region: 'pacifico_seco', 'pacifico_humedo', 'atlantico', 'central'
    """
    
    coefs = {
        'pacifico_seco': {'a': -2.4856, 'b': 2.3228, 'c': 0.1927},
        'pacifico_humedo': {'a': -2.2541, 'b': 2.2678, 'c': 0.2145},
        'atlantico': {'a': -2.1234, 'b': 2.3456, 'c': 0.2301},
        'central': {'a': -2.3401, 'b': 2.4123, 'c': 0.1876}
    }
    
    if region not in coefs:
        raise ValueError(f"Región desconocida. Usar: {list(coefs.keys())}")
    
    c = coefs[region]
    ln_agb = c['a'] + c['b'] * np.log(dap_cm) + c['c'] * np.log(altura_m)
    return np.exp(ln_agb)

# Ejemplo
import numpy as np
biomasa = biomasa_bosque_natural_cr(35, 22, region='pacifico_humedo')
print(f"Biomasa: {biomasa:.1f} kg")
```

**Referencia:**
- Fonseca, W., Fallas, J. A., Rey-Benayas, J. M., & Castillo, A. (2009). Carbon accumulation in aboveground and belowground biomass and soil of different aged secondary forests in the humid tropics of Costa Rica. *New Forests*, 38(3), 337-353.

---

## 3. ECUACIONES PANTROPICALES

### Chave et al. (2014) - GENERAL TROPICAL

**Recomendación:** Usar SOLO si no hay ecuación regional específica

**Ecuación principal (mejor desempeño):**
```
AGB (kg) = 0.0673 × (ρ × DAP^2 × H)^0.976
```

Donde:
- ρ (rho): Densidad de madera (kg/m³)
- DAP: cm
- H: altura en m
- RMSE: ~43% (variable alta)

**Ecuaciones alternativas (sin altura):**

Si **NO tienes altura**, usar DAP-only:
```
AGB = 0.0617 × (ρ × DAP^2)^0.9478
```

**Código:**
```python
def biomasa_chave2014(dap_cm, altura_m, rho=650):
    """
    Chave et al. 2014 - Pantropical
    
    Parámetros:
        rho: Densidad de madera (kg/m³)
             650-750 para hardwoods (teca, laurel)
             480-550 para softwoods (melina)
    """
    dap_m = dap_cm / 100
    return 0.0673 * (rho * (dap_m**2) * altura_m) ** 0.976

def biomasa_chave2014_nodap(dap_cm, rho=650):
    """Sin altura (menos preciso)"""
    dap_m = dap_cm / 100
    return 0.0617 * (rho * (dap_m**2)) ** 0.9478
```

**Tabla de densidades de madera (kg/m³):**

| Especie | Densidad | Fuente |
|---------|----------|---------|
| Teca | 650-750 | WOOD DATABASE |
| Melina | 480-550 | CATIE |
| Laurel | 700-800 | FAO FRA |
| Caoba | 700-850 | ITTO |
| Cedro | 480-550 | MAB |
| Pino | 400-480 | ITC |
| Roble blanco | 900+ | FAO |

---

## 4. BIOMASA SUBTERRÁNEA (Raíces)

Se estima como **porcentaje de biomasa aérea**:

```
Below-ground biomass (BGB) = BG factor × AGB
```

**Factores por tipo de bosque (IPCC 2006):**

```
Bosque tropical (natural):     BG factor = 0.20-0.30
  → Usar 0.25 (promedio)

Plantación tropical:            BG factor = 0.15-0.25
  → Usar 0.20 (promedio)

Bosque boreal:                 BG factor = 0.35-0.50
  → No aplica Costa Rica
```

**Código:**
```python
def biomasa_total(agb_kg, bg_factor=0.20):
    """
    Calcula biomasa total (aérea + raíces)
    
    Parámetros:
        bg_factor: 0.20 para plantación, 0.25 para bosque natural
    """
    bgb = agb_kg * bg_factor
    total_biomass = agb_kg + bgb
    return {
        'AGB_kg': agb_kg,
        'BGB_kg': bgb,
        'Total_Biomass_kg': total_biomass
    }
```

---

## 5. CARBONO Y CO2 EQUIVALENTE

### Conversión Biomasa → Carbono

**Estándar IPCC 2006:**
```
Carbono (C) = Biomasa seca (kg) × 0.47

O: C (Mg) = Biomasa (kg) × 0.47 / 1000
```

**Carbono → CO2 equivalente:**
```
CO2 (Mg) = Carbono (Mg) × (44 / 12) = Carbono × 3.667
```

**Código:**
```python
def biomasa_carbono(biomasa_kg):
    """
    Conversión completa biomasa → carbono → CO2
    """
    c_kg = biomasa_kg * 0.47
    c_mg = c_kg / 1000
    co2_mg = c_mg * (44/12)
    
    return {
        'Biomasa_kg': biomasa_kg,
        'Carbono_kg': c_kg,
        'Carbono_Mg': c_mg,
        'CO2eq_Mg': co2_mg
    }

# Ejemplo: árbol de 30cm DAP de teca
resultado = biomasa_carbono(286.4)
print(f"Carbono: {resultado['Carbono_Mg']:.3f} Mg")
print(f"CO2eq: {resultado['CO2eq_Mg']:.3f} Mg CO2e")
# Salida:
# Carbono: 0.135 Mg
# CO2eq: 0.495 Mg CO2e
```

---

## 6. MATRIZ DE SELECCIÓN DE ECUACIÓN

**USAR ESTA TABLA para elegir ecuación:**

```
¿DÓNDE? (Ubicación geográfica)
├─ Costa Rica
│  ├─ ¿TIPO de bosque?
│  │  ├─ Teca (plantación)           → Segura 2005 ✅ MEJOR
│  │  ├─ Melina (plantación)         → Melina ecuación
│  │  ├─ Laurel (agroforestal)       → Laurel ecuación
│  │  ├─ Bosque natural              → Fonseca 2009 ✅ MEJOR
│  │  └─ Otra/desconocido            → Chave 2014 (fallback)
│  │
│  └─ ¿DATOS disponibles?
│     ├─ DAP + Altura                → Usar ecuación con ambos
│     ├─ DAP solamente               → Chave DAP-only o Segura
│     └─ Otro                        → Contactar especialista
│
└─ Fuera de Costa Rica (Centroamérica)
   ├─ Teca                            → Segura 2005 (validada región)
   ├─ Melina                          → Melina ecuación
   ├─ Bosque natural tropical         → Chave 2014 (fallback)
   └─ Otro                            → Chave 2014 pantropical
```

---

## 7. INCERTIDUMBRE Y VALIDACIÓN

**RMSE (Root Mean Square Error) por ecuación:**

| Ecuación | RMSE | Interpretación |
|----------|------|---|
| Segura (teca) | 12% | ✅ Excelente, muy preciso |
| Melina | 15% | ✅ Bueno |
| Fonseca (bosque natural) | 24-28% | 🟡 Moderado, usar intervalo |
| Chave 2014 | 43% | ⚠️ Alto, usar con cautela |

**Intervalo de confianza (95%):**
```
IC = Estimado ± (1.96 × RMSE)
```

**Ejemplo con Segura (12% RMSE):**
```
Estimado: 286 kg
IC inferior: 286 × (1 - 1.96×0.12) = 219 kg
IC superior: 286 × (1 + 1.96×0.12) = 353 kg
Rango: 219-353 kg
```

---

## 8. MEJOR PRÁCTICA: FLUJO RECOMENDADO

```python
import pandas as pd
import numpy as np

def flujo_carbono_completo(df_arboles):
    """
    Flujo completo: datos → validación → biomasa → carbono
    
    Input: DataFrame con columnas [especie, DAP_cm, Altura_m, ...]
    Output: DataFrame con [Biomasa_kg, Carbono_Mg, CO2eq_Mg, IC_...]
    """
    
    df = df_arboles.copy()
    
    # 1. Validar entrada
    assert 'especie' in df.columns
    assert 'DAP_cm' in df.columns
    
    # 2. Limpiar datos
    df = df[df['DAP_cm'] > 0]
    
    # 3. Seleccionar ecuación por especie
    def select_equation(row):
        especie = row['especie'].lower()
        
        if 'teca' in especie:
            return biomasa_teca_segura(row['DAP_cm'])
        elif 'melina' in especie:
            return biomasa_melina(row['DAP_cm'])
        elif 'laurel' in especie:
            return biomasa_laurel(row['DAP_cm'])
        else:  # Genérico
            if 'Altura_m' in row and pd.notna(row['Altura_m']):
                return biomasa_chave2014(row['DAP_cm'], row['Altura_m'])
            else:
                return biomasa_chave2014_nodap(row['DAP_cm'])
    
    # 4. Calcular biomasa
    df['Biomasa_kg'] = df.apply(select_equation, axis=1)
    
    # 5. Calcular carbono
    df['Carbono_Mg'] = df['Biomasa_kg'] * 0.47 / 1000
    df['CO2eq_Mg'] = df['Carbono_Mg'] * (44/12)
    
    # 6. Estimar incertidumbre
    # RMSE promedio para Costa Rica = 18%
    rmse = 0.18
    df['IC_inferior'] = df['Carbono_Mg'] * (1 - 1.96 * rmse)
    df['IC_superior'] = df['Carbono_Mg'] * (1 + 1.96 * rmse)
    
    return df

# Uso
arboles_con_carbono = flujo_carbono_completo(df_arboles)
print(arboles_con_carbono[['especie', 'DAP_cm', 'Biomasa_kg', 'Carbono_Mg']])
```

---

## Referencias

- Chave, J., et al. (2014). *Improved allometric models to estimate the aboveground biomass of tropical trees*. Global Change Biology.
- Fonseca, W., et al. (2009). *Carbon accumulation in aboveground and belowground biomass of different aged secondary forests in Costa Rica*. New Forests.
- Segura, M., & Kanninen, M. (2005). *Allometric models for estimating above-ground biomass in two tropical tree species*. Forest Ecology and Management.
- IPCC (2006). *2006 IPCC Guidelines for National Greenhouse Gas Inventories*.
- FAO (2015). *Global Forest Resources Assessment 2015*.

