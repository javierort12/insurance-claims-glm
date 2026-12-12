"""
Script: 02_modelo_glm.py
Descripción: Ajusta GLM Poisson (frecuencia) y GLM Gamma (severidad) para calcular Prima Pura.
"""
import os
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    ruta_datos = "./data/insurance_claims.csv"
    if not os.path.exists(ruta_datos):
        raise FileNotFoundError("Ejecuta primero: python src/01_generar_datos.py")

    df = pd.read_csv(ruta_datos)

    modelo_frec = smf.glm(
        formula="num_siniestros ~ edad_conductor + antiguedad_vehiculo + C(zona_riesgo)",
        data=df,
        family=sm.families.Poisson(),
        offset=np.log(df["exposicion"])
    ).fit()

    print("\n================ MODELO DE FRECUENCIA (POISSON) ================")
    print(modelo_frec.summary())

    df_sev = df[df["num_siniestros"] > 0].copy()
    df_sev["costo_promedio"] = df_sev["costo_total"] / df_sev["num_siniestros"]

    modelo_sev = smf.glm(
        formula="costo_promedio ~ edad_conductor + antiguedad_vehiculo + C(zona_riesgo)",
        data=df_sev,
        family=sm.families.Gamma(link=sm.families.links.Log())
    ).fit()

    print("\n================ MODELO DE SEVERIDAD (GAMMA) ================")
    print(modelo_sev.summary())

    df_pred = df.copy()
    df_pred["frecuencia_esp"] = modelo_frec.predict(df_pred, offset=np.zeros(len(df_pred)))
    df_pred["severidad_esp"] = modelo_sev.predict(df_pred)
    df_pred["prima_pura"] = df_pred["frecuencia_esp"] * df_pred["severidad_esp"]

    print("\nPrima Pura promedio estimada por Zona de Riesgo:")
    print(df_pred.groupby("zona_riesgo")["prima_pura"].mean().round(2))

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df_pred, x="zona_riesgo", y="prima_pura", order=["Rural", "Suburbana", "Urbana"])
    plt.title("Distribución de la Prima Pura Anual Estimada por Zona de Riesgo")
    plt.xlabel("Zona de Riesgo")
    plt.ylabel("Prima Pura Estimada ($)")
    plt.grid(axis="y", alpha=0.3)

    os.makedirs("./docs", exist_ok=True)
    plt.savefig("./docs/prima_pura_zona.png", dpi=150, bbox_inches="tight")
    print("\nGráfica guardada en ./docs/prima_pura_zona.png")

if __name__ == "__main__":
    main()