"""
Pipeline de Volcado (ETL) Sesión 1 (Simulador).
Extrae datos del JSON canónico de Sesión 1 y genera:
1. Agregados (population_stats).
2. JSON unitarios para TODOS los 39 conductores con sus KPIs estáticos.
"""
import os
import json

# Rutas
S1_CANONICAL = "/Users/fmillar/Proyectos_Desarrollo/IMNeuro/data/structured/kpis_sesion1_canonical.json"
DATA_STORE = "/Users/fmillar/Proyectos_Desarrollo/IMNeuro/src/neuro-dashboard/public/data_store/session1"

def build_s1():
    print("[1] Iniciando Volcado data Sesión 1...")
    
    with open(S1_CANONICAL, 'r') as f:
        data = json.load(f)
        
    # 1. Volcar Aggregate
    aggregate_path = f"{DATA_STORE}/aggregate/hrv_gsr_baseline.json"
    aggs = {
        "metadata": data.get("metadata", {}),
        "population_stats": data.get("population_stats", {})
    }
    with open(aggregate_path, 'w') as f:
        json.dump(aggs, f, indent=2, ensure_ascii=False)
    print("    [X] Agregados guardados.")
        
    # 2. Volcar Unitarios (39 conductores)
    censo = data.get("censo", [])
    count = 0
    for driver in censo:
        nombre = driver.get("nombre", "unknown")
        # sanitize name for filename
        safe_name = nombre.strip().replace(" ", "_").lower()
        
        driver_path = f"{DATA_STORE}/unit/{safe_name}_s1.json"
        
        with open(driver_path, 'w') as f:
            json.dump({
                "conductor": nombre,
                "terminal": driver.get("terminal"),
                "driver_id": driver.get("driver_id"),
                "demographics": {
                    "age": driver.get("age"),
                    "gender": driver.get("gender", "").strip()
                },
                "metrics_gsr": {
                    "basal": driver.get('kpi1_gsr_basal'),
                    "peak": driver.get('kpi2_gsr_peak'),
                    "volatilidad": driver.get('kpi3_gsr_volatilidad'),
                    "amplitud": driver.get('kpi4_gsr_amplitud')
                },
                "metrics_performance": {
                    "latencia_media_s": driver.get('kpi6_latencia_media_s'),
                    "tasa_respuesta": driver.get('kpi8_tasa_respuesta'),
                    "fix_to_click_s": driver.get('kpi10_fix_to_click_s'),
                    "sal_avg_ms": driver.get('sal_avg_ms')
                }
            }, f, indent=2, ensure_ascii=False)
        count += 1
        
    print(f"    [X] {count} registros individuales generados en S1/unit/.")
    
    # 3. QA Auditoría rápida
    meta = data.get("metadata", {})
    total_expected = meta.get("total_drivers", 39)
    if count == total_expected:
         print(f"    [X] PASS QA: Todos los {count} conductores extraídos correctamente.")
    else:
         print(f"    [!] FAIL QA: Se extrajeron {count} pero se esperaban {total_expected}.")
         
    print("\n✅ Proceso S1 Completado.")

if __name__ == '__main__':
    build_s1()
