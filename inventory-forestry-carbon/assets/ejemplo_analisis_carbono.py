#!/usr/bin/env python3
"""
Ejemplo compilable: Análisis de Carbono Forestal - UNA

Este script demuestra el flujo completo desde datos de inventario
hasta reporte de carbono conforme a PPCN 2.0.

Requisitos:
    pip install pandas numpy geopandas shapely

Uso:
    python3 analisis_carbono_ejemplo.py
"""

import pandas as pd
import numpy as np
from datetime import datetime

# =============================================================================
# 1. CREAR DATOS DE EJEMPLO (simular Survey123 + TDC6)
# =============================================================================

def crear_datos_ejemplo():
    """
    Simula datos de inventario arbóreo de UNA campus San Ramón.
    Plantación de teca con 5 años de crecimiento.
    """
    
    # Datos de árboles (como si vinieran de Survey123)
    np.random.seed(42)
    
    n_arboles = 150
    
    datos = {
        'arbol_id': range(1, n_arboles + 1),
        'parcela': np.random.choice(['P1', 'P2', 'P3', 'P4', 'P5'], n_arboles),
        'especie': np.random.choice(['teca', 'teca', 'teca', 'melina', 'laurel'], n_arboles),
        'dap_cm': np.random.normal(loc=28, scale=6, size=n_arboles),
        'altura_m': np.random.normal(loc=21, scale=4, size=n_arboles),
        'estado': np.random.choice(['vivo', 'vivo', 'vivo', 'vivo', 'enfermo', 'muerto'], 
                                   n_arboles, p=[0.85, 0.05, 0.05, 0.03, 0.01, 0.01]),
        'fecha_medicion': '2023-06-15'
    }
    
    df = pd.DataFrame(datos)
    
    # Validar y limpiar
    df = df[df['dap_cm'] > 5]  # Mínimo 5cm
    df = df[df['altura_m'] > 2]  # Mínimo 2m
    
    print(f"✅ Datos de ejemplo creados: {len(df)} árboles válidos")
    return df

# =============================================================================
# 2. ECUACIONES ALOMÉTRICAS
# =============================================================================

def biomasa_arbole(especie, dap_cm, altura_m=None, rho=500):
    """
    Calcula biomasa aérea según ecuación específica de especie.
    
    Parámetros:
        especie: 'teca', 'melina', 'laurel', 'otro'
        dap_cm: Diámetro a altura del pecho (cm)
        altura_m: Altura total (m), opcional para teca
        rho: Densidad de madera (kg/m³)
    
    Retorna:
        Biomasa en kg materia seca
    """
    
    especie = especie.lower().strip()
    
    if 'teca' in especie:
        # Segura & Kanninen 2005 - Teca Costa Rica
        return 0.2524 * (dap_cm ** 2.0994)
    
    elif 'melina' in especie:
        # Gmelina arborea
        return 0.2089 * (dap_cm ** 2.1089)
    
    elif 'laurel' in especie:
        # Cordia alliodora
        return 0.1898 * (dap_cm ** 2.3846)
    
    else:  # Pantropical Chave 2014
        if altura_m is None or pd.isna(altura_m):
            altura_m = 20  # Default si falta altura
        dap_m = dap_cm / 100
        return 0.0673 * (rho * (dap_m**2) * altura_m) ** 0.976

def biomasa_a_carbono(biomasa_kg, fraccion_c=0.47):
    """
    Convierte biomasa a carbono y CO2 equivalente (IPCC 2006).
    
    Parámetros:
        biomasa_kg: Biomasa en kg materia seca
        fraccion_c: Fracción de carbono (default 0.47 para tropicales)
    
    Retorna:
        dict con Carbono_kg, Carbono_Mg, CO2eq_Mg
    """
    
    c_kg = biomasa_kg * fraccion_c
    c_mg = c_kg / 1000  # kg → Mg (toneladas métricas)
    co2_eq = c_mg * (44 / 12)  # Factor IPCC
    
    return {
        'Carbono_kg': c_kg,
        'Carbono_Mg': c_mg,
        'CO2eq_Mg': co2_eq
    }

# =============================================================================
# 3. ANÁLISIS DE DATOS
# =============================================================================

def analizar_inventario(df):
    """
    Calcula biomasa y carbono para todos los árboles.
    Agrupa por parcela y especie.
    """
    
    print("\n" + "=" * 70)
    print("ANÁLISIS DE INVENTARIO ARBÓREO")
    print("=" * 70)
    
    # Filtrar solo árboles vivos para análisis de carbono
    df_vivos = df[df['estado'] == 'vivo'].copy()
    
    print(f"\nÁrboles totales: {len(df)}")
    print(f"Árboles vivos (para análisis): {len(df_vivos)}")
    print(f"Tasa de mortalidad: {(1 - len(df_vivos)/len(df))*100:.1f}%")
    
    # Calcular biomasa
    df_vivos['Biomasa_kg'] = df_vivos.apply(
        lambda row: biomasa_arbole(row['especie'], row['dap_cm'], row['altura_m']),
        axis=1
    )
    
    # Calcular carbono
    carbono_dict = df_vivos['Biomasa_kg'].apply(biomasa_a_carbono)
    df_vivos[['Carbono_kg', 'Carbono_Mg', 'CO2eq_Mg']] = pd.DataFrame(
        carbono_dict.tolist(), 
        index=df_vivos.index
    )
    
    # Biomasa subterránea (plantación: 20% de AGB)
    df_vivos['Biomasa_subterranea_kg'] = df_vivos['Biomasa_kg'] * 0.20
    df_vivos['Biomasa_total_kg'] = df_vivos['Biomasa_kg'] + df_vivos['Biomasa_subterranea_kg']
    
    # Carbono total (con raíces)
    carbono_total_dict = df_vivos['Biomasa_total_kg'].apply(biomasa_a_carbono)
    df_vivos[['Carbono_total_kg', 'Carbono_total_Mg', 'CO2eq_total_Mg']] = pd.DataFrame(
        carbono_total_dict.tolist(),
        index=df_vivos.index
    )
    
    return df_vivos

# =============================================================================
# 4. RESUMEN Y REPORTERÍA
# =============================================================================

def generar_resumen(df_vivos):
    """
    Genera resumen estadístico y de carbono.
    """
    
    print("\n" + "=" * 70)
    print("RESUMEN GENERAL")
    print("=" * 70)
    
    # Estadísticas de DAP
    print(f"\nDiámetro a la altura del pecho (DAP):")
    print(f"  Promedio:        {df_vivos['dap_cm'].mean():.1f} cm")
    print(f"  Desviación std:  {df_vivos['dap_cm'].std():.1f} cm")
    print(f"  Mínimo - Máximo: {df_vivos['dap_cm'].min():.1f} - {df_vivos['dap_cm'].max():.1f} cm")
    
    # Estadísticas de altura
    print(f"\nAltura total:")
    print(f"  Promedio:        {df_vivos['altura_m'].mean():.1f} m")
    print(f"  Desviación std:  {df_vivos['altura_m'].std():.1f} m")
    print(f"  Mínimo - Máximo: {df_vivos['altura_m'].min():.1f} - {df_vivos['altura_m'].max():.1f} m")
    
    # RESUMEN DE CARBONO - TOTAL
    print(f"\n" + "=" * 70)
    print("STOCK DE CARBONO")
    print("=" * 70)
    
    biomasa_total_mg = df_vivos['Biomasa_total_kg'].sum() / 1000
    carbono_total_mg = df_vivos['Carbono_total_Mg'].sum()
    co2_eq_total = df_vivos['CO2eq_total_Mg'].sum()
    
    print(f"\nPor hectárea (estimado):")
    num_parcelas = df_vivos['parcela'].nunique()
    area_ha = num_parcelas * 0.5  # Asumir 0.5 ha por parcela
    
    print(f"  Biomasa total:    {biomasa_total_mg/area_ha:.1f} Mg/ha")
    print(f"  Carbono total:    {carbono_total_mg/area_ha:.1f} Mg C/ha")
    print(f"  CO2 equivalente:  {co2_eq_total/area_ha:.1f} Mg CO2e/ha")
    
    print(f"\nTotal del inventario (estimado en {area_ha:.1f} ha):")
    print(f"  Biomasa:          {biomasa_total_mg:,.1f} Mg")
    print(f"  Carbono:          {carbono_total_mg:,.1f} Mg C")
    print(f"  CO2 equivalente:  {co2_eq_total:,.1f} Mg CO2e")
    print(f"  CO2 equivalente:  {int(co2_eq_total):,} toneladas de CO2")
    
    # Por ESPECIE
    print(f"\n" + "=" * 70)
    print("POR ESPECIE")
    print("=" * 70)
    
    resumen_especie = df_vivos.groupby('especie').agg({
        'Biomasa_kg': ['count', 'mean', 'sum'],
        'Carbono_total_Mg': 'sum',
        'CO2eq_total_Mg': 'sum',
        'dap_cm': 'mean'
    }).round(2)
    
    print("\nEspecie             | # Árboles | DAP promedio | Carbono total (Mg C)")
    print("-" * 65)
    
    for especie in df_vivos['especie'].unique():
        subset = df_vivos[df_vivos['especie'] == especie]
        n = len(subset)
        dap_prom = subset['dap_cm'].mean()
        c_total = subset['Carbono_total_Mg'].sum()
        print(f"{especie:16} |   {n:3d}     |    {dap_prom:5.1f} cm   |    {c_total:8.2f}")
    
    # Por PARCELA
    print(f"\n" + "=" * 70)
    print("POR PARCELA")
    print("=" * 70)
    
    print("\nParcela | # Árboles | Carbono Total (Mg C) | CO2eq (toneladas)")
    print("-" * 65)
    
    for parcela in sorted(df_vivos['parcela'].unique()):
        subset = df_vivos[df_vivos['parcela'] == parcela]
        n = len(subset)
        c_total = subset['Carbono_total_Mg'].sum()
        co2_total = subset['CO2eq_total_Mg'].sum()
        print(f"  {parcela}   |    {n:3d}     |       {c_total:7.2f}       |      {int(co2_total):,}")
    
    return {
        'biomasa_mg': biomasa_total_mg,
        'carbono_mg': carbono_total_mg,
        'co2_eq': co2_eq_total,
        'area_ha': area_ha
    }

# =============================================================================
# 5. VALIDACIÓN QA/QC
# =============================================================================

def validar_datos(df):
    """
    Realiza validación de calidad de datos.
    """
    
    print(f"\n" + "=" * 70)
    print("VALIDACIÓN DE CALIDAD (QA/QC)")
    print("=" * 70)
    
    problemas = []
    
    # 1. DAP fuera de rango
    dap_bajo = (df['dap_cm'] < 5).sum()
    if dap_bajo > 0:
        problemas.append(f"  ⚠️ {dap_bajo} árboles con DAP < 5 cm")
    
    dap_alto = (df['dap_cm'] > 150).sum()
    if dap_alto > 0:
        problemas.append(f"  ⚠️ {dap_alto} árboles con DAP > 150 cm")
    
    # 2. Altura inconsistente
    ratio_bajo = ((df['altura_m'] / (df['dap_cm'] / 100)) < 20).sum()
    if ratio_bajo > 0:
        problemas.append(f"  ⚠️ {ratio_bajo} árboles con H/DAP < 20")
    
    # 3. Especies identificadas
    sin_especie = df['especie'].isna().sum()
    if sin_especie > 0:
        problemas.append(f"  ⚠️ {sin_especie} árboles sin especie")
    
    if not problemas:
        print("\n✅ Todos los datos validados correctamente")
    else:
        print("\nProblemas encontrados:")
        for p in problemas:
            print(p)
    
    print(f"\nResumen de estado:")
    print(f"  Vivos:           {(df['estado'] == 'vivo').sum()}")
    print(f"  Enfermos:        {(df['estado'] == 'enfermo').sum()}")
    print(f"  Muertos en pie:  {(df['estado'] == 'muerto').sum()}")

# =============================================================================
# 6. MAIN - EJECUTAR ANÁLISIS
# =============================================================================

def main():
    """
    Flujo principal del análisis.
    """
    
    print("\n" + "🌳" * 35)
    print("ANÁLISIS DE CARBONO FORESTAL - UNA Campus San Ramón")
    print("🌳" * 35)
    
    # 1. Crear datos
    df = crear_datos_ejemplo()
    
    # 2. Validar
    validar_datos(df)
    
    # 3. Analizar
    df_vivos = analizar_inventario(df)
    
    # 4. Generar resumen
    resumen = generar_resumen(df_vivos)
    
    # 5. PPCN 2.0 (simulación de cambio temporal)
    print(f"\n" + "=" * 70)
    print("PROYECCIÓN PPCN 2.0 (Simulación 5 años)")
    print("=" * 70)
    
    # Asumir crecimiento del 8% anual
    crecimiento_anual = 0.08
    
    print(f"\nAsumiendo crecimiento anual: {crecimiento_anual*100:.1f}%\n")
    
    print("Año | Stock C (Mg) | Stock CO2e (Mg) | Cambio anual CO2e")
    print("-" * 60)
    
    stock_inicial = resumen['carbono_mg']
    
    for año in range(0, 6):
        stock = stock_inicial * (1 + crecimiento_anual) ** año
        stock_co2 = stock * (44/12)
        
        if año == 0:
            print(f" {año}  |    {stock:7.1f}      |     {stock_co2:8.1f}      |       --")
        else:
            cambio = stock - (stock_inicial * (1 + crecimiento_anual) ** (año-1))
            cambio_co2 = cambio * (44/12)
            print(f" {año}  |    {stock:7.1f}      |     {stock_co2:8.1f}      |     +{cambio_co2:6.1f}")
    
    # Créditos verificables (5 años)
    stock_final = stock_inicial * (1 + crecimiento_anual) ** 5
    creditos = (stock_final - stock_inicial) * (44/12) * 0.95  # 95% factor conservador
    
    print(f"\n✅ Créditos PPCN 2.0 (5 años): {int(creditos):,} Mg CO2e")
    
    # Tabla final
    print(f"\n" + "=" * 70)
    print("RESUMEN FINAL")
    print("=" * 70)
    print(f"""
Inventario realizado:  {datetime.now().strftime('%Y-%m-%d')}
Área analizada:        {resumen['area_ha']:.1f} ha
Árboles medidos:       {len(df)} (vivos: {len(df_vivos)})

STOCK ACTUAL DE CARBONO:
  • Carbono:           {resumen['carbono_mg']:,.0f} Mg C
  • CO2 equivalente:   {resumen['co2_eq']:,.0f} Mg CO2e
  
Por hectárea:
  • Carbono:           {resumen['carbono_mg']/resumen['area_ha']:.1f} Mg C/ha
  • CO2 equivalente:   {resumen['co2_eq']/resumen['area_ha']:.1f} Mg CO2e/ha

Este inventario representa un sumidero de carbono verificable
conforme a PPCN 2.0 (Programa País Carbono Neutralidad).
""")
    
    print("\n" + "🌳" * 35)

if __name__ == '__main__':
    main()
