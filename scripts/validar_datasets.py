
# ============================================================
# FINPREDICT | FASE III
# DATA QUALITY GATE
# Validación automatizada de datasets para CI/CD
# ============================================================

from pathlib import Path

import joblib
import numpy as np
import pandas as pd


# ============================================================
# 1. CONFIGURACIÓN
# ============================================================

RUTA_BASE = Path(__file__).resolve().parent.parent

RUTA_MODELO = (
    RUTA_BASE / "model" / "finpredict_modelo.joblib"
)

ARTEFACTO = joblib.load(RUTA_MODELO)

COLUMNAS_PREDICTORAS = ARTEFACTO["columnas_predictoras"]

TARGET = "incumplimiento_90d"

DATASETS = {
    "Desarrollo": (
        RUTA_BASE / "data" / "finpredict_desarrollo_v2.parquet"
    ),
    "Evaluación": (
        RUTA_BASE / "data" / "finpredict_evaluacion_v2.parquet"
    ),
}


# ============================================================
# 2. VALIDACIÓN DEL DATASET
# ============================================================

def validar_dataset(nombre, ruta):

    print(f"\nDATASET: {nombre.upper()}")
    print("-" * 65)

    # Control 1: Existencia del archivo
    assert ruta.is_file(), (
        f"Archivo no encontrado: {ruta}"
    )

    print("[OK] Archivo disponible")

    # Control 2: Lectura y población
    df = pd.read_parquet(ruta)

    assert not df.empty, (
        f"El dataset {nombre} está vacío."
    )

    print(f"[OK] Registros: {len(df):,}")
    print(f"     Columnas: {df.shape[1]:,}")

    # Control 3: Esquema requerido
    columnas_requeridas = (
        list(COLUMNAS_PREDICTORAS) + [TARGET]
    )

    faltantes = [
        columna
        for columna in columnas_requeridas
        if columna not in df.columns
    ]

    assert not faltantes, (
        f"Columnas requeridas faltantes: {faltantes}"
    )

    print("[OK] Esquema de datos completo")

    # Control 4: Tipos numéricos
    no_numericas = [
        columna
        for columna in COLUMNAS_PREDICTORAS
        if (
            not pd.api.types.is_numeric_dtype(df[columna])
            or pd.api.types.is_bool_dtype(df[columna])
        )
    ]

    assert not no_numericas, (
        f"Variables no numéricas: {no_numericas}"
    )

    print("[OK] Tipos numéricos correctos")

    # Control 5: Valores nulos
    total_nulos = int(
        df[columnas_requeridas].isna().sum().sum()
    )

    assert total_nulos == 0, (
        f"Valores nulos detectados: {total_nulos:,}"
    )

    print(f"[OK] Valores nulos: {total_nulos:,}")

    # Control 6: Valores finitos
    valores = df[COLUMNAS_PREDICTORAS].to_numpy(
        dtype=float
    )

    assert np.isfinite(valores).all(), (
        "Se detectaron valores no finitos."
    )

    print("[OK] Variables predictoras finitas")

    # Control 7: Dominio de la variable objetivo
    valores_target = set(df[TARGET].unique())

    assert valores_target == {0, 1}, (
        f"Dominio del target inválido: {valores_target}"
    )

    print("[OK] Variable objetivo binaria")

    # Indicadores descriptivos
    eventos = int(df[TARGET].sum())
    tasa_eventos = df[TARGET].mean()

    print("-" * 65)
    print(f"Eventos de incumplimiento: {eventos:,}")
    print(f"Tasa de incumplimiento: {tasa_eventos:.2%}")
    print("RESULTADO: 7 DE 7 CONTROLES SUPERADOS")

    return len(df)


# ============================================================
# 3. EJECUCIÓN DEL QUALITY GATE
# ============================================================

def main():

    print("=" * 65)
    print("FINPREDICT | DATA QUALITY GATE")
    print("=" * 65)

    total_registros = 0

    for nombre, ruta in DATASETS.items():

        total_registros += validar_dataset(
            nombre,
            ruta
        )

    print("\n" + "=" * 65)
    print("RESUMEN DEL CONTROL DE CALIDAD")
    print("=" * 65)

    print(f"Datasets validados: {len(DATASETS)}")
    print(f"Registros totales: {total_registros:,}")
    print(f"Variables predictoras: {len(COLUMNAS_PREDICTORAS)}")
    print("Controles superados: 14 de 14")
    print("ESTADO DEL QUALITY GATE: APROBADO")
    print("=" * 65)


if __name__ == "__main__":
    main()
