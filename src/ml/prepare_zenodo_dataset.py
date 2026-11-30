"""
Módulo de Procesamiento del Dataset Zenodo (Alfaifi & Mohamed, 2025).
DOI: 10.5281/zenodo.16729583 - "Drying coffee beans with an innovative microwave mixing system: Heat uniformity and drying kinetics"

Procesa la tabla suplementaria experimental 'Table S1 - for reviewing purpose.xlsx',
extrayendo las réplicas (Trial 1, 2, 3) para cada tratamiento de secado:
  - MW with Mixing (Microondas con mezclado)
  - MW without Mixing (Microondas estático)
  - Oven (Horno convectivo de secado)

Aplica submuestreo cada 60 segundos y exporta el archivo estructurado y limpio a CSV.
"""

from pathlib import Path
from typing import Optional
import pandas as pd


ZENODO_EXCEL_PATH = Path("articulo/Table S1 - for reviewing purpose.xlsx")
OUTPUT_CSV_PATH = Path("data/dataset_secado_cafe.csv")


def process_zenodo_excel(
    excel_path: Path = ZENODO_EXCEL_PATH,
    output_csv_path: Path = OUTPUT_CSV_PATH,
    step_seconds: int = 60
) -> pd.DataFrame:
    """
    Lee y estructura el archivo Excel experimental de Zenodo.
    
    Parámetros:
        excel_path: Ruta al archivo 'Table S1 - for reviewing purpose.xlsx'.
        output_csv_path: Ruta de salida para el archivo CSV procesado.
        step_seconds: Intervalo de submuestreo en segundos (por defecto 60 s).
        
    Retorna:
        DataFrame ordenado con columnas:
        ['Metodo_Secado', 'Trial', 'Tiempo_Transcurrido_Min', 'Temp_Grano', 'Tiempo_Restante_Horas']
    """
    if not excel_path.exists():
        raise FileNotFoundError(f"No se encontró el archivo experimental en '{excel_path}'.")

    # Los encabezados se encuentran en la fila 14 (índice 13 en skiprows=13)
    raw_df = pd.read_excel(excel_path, skiprows=13)

    methods_config = [
        ("MW with Mixing", [1, 2, 3]),
        ("MW without Mixing", [6, 7, 8]),
        ("Oven", [11, 12, 13])
    ]

    records = []
    for method_name, col_indices in methods_config:
        for trial_num, col_idx in enumerate(col_indices, 1):
            series = raw_df.iloc[:, col_idx].dropna()
            if series.empty:
                continue

            # Duración total del ensayo en segundos (último tiempo registrado)
            max_time_sec = float(raw_df.iloc[series.index[-1], 0])

            for idx in series.index:
                t_sec = int(raw_df.iloc[idx, 0])
                if t_sec % step_seconds == 0:
                    temp_val = float(series.loc[idx])
                    t_transcurrido_min = round(t_sec / 60.0, 1)
                    t_restante_horas = round(max(0.0, (max_time_sec - t_sec) / 3600.0), 3)

                    records.append({
                        "Metodo_Secado": method_name,
                        "Trial": f"Trial {trial_num}",
                        "Tiempo_Transcurrido_Min": t_transcurrido_min,
                        "Temp_Grano": round(temp_val, 2),
                        "Tiempo_Restante_Horas": t_restante_horas
                    })

    clean_df = pd.DataFrame(records)

    # Validar que no contenga nulos
    clean_df = clean_df.dropna().reset_index(drop=True)

    output_csv_path.parent.mkdir(parents=True, exist_ok=True)
    clean_df.to_csv(output_csv_path, index=False)
    return clean_df


if __name__ == "__main__":
    df = process_zenodo_excel()
    print(f"Dataset generado exitosamente en '{OUTPUT_CSV_PATH}'")
    print(f"Total de registros: {len(df)}")
    print(df.groupby(["Metodo_Secado", "Trial"]).size())
