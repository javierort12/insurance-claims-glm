"""
Script: 01_generar_datos.py
Descripción: Genera una cartera sintética de seguros de auto con frecuencia (Poisson) y severidad (Gamma).
"""
import os
import numpy as np
import pandas as pd

def generar_cartera_seguros(n_polizas: int = 5000, semilla: int = 42) -> pd.DataFrame:
    np.random.seed(semilla)

    edad_conductor = np.random.randint(18, 75, size=n_polizas)
    antiguedad_vehiculo = np.random.randint(0, 16, size=n_polizas)
    zona_riesgo = np.random.choice(["Rural", "Suburbana", "Urbana"], size=n_polizas, p=[0.25, 0.35, 0.40])
    exposicion = np.round(np.random.uniform(0.2, 1.0, size=n_polizas), 3)

    efecto_zona_frec = np.where(zona_riesgo == "Urbana", 0.45, np.where(zona_riesgo == "Suburbana", 0.15, 0.0))
    efecto_edad_frec = np.where(edad_conductor < 25, 0.50, -0.01 * (edad_conductor - 25))

    log_lambda = np.log(exposicion) - 2.3 + efecto_zona_frec + efecto_edad_frec + 0.02 * antiguedad_vehiculo
    num_siniestros = np.random.poisson(lam=np.exp(log_lambda))

    efecto_zona_sev = np.where(zona_riesgo == "Urbana", 0.25, np.where(zona_riesgo == "Suburbana", 0.10, 0.0))
    log_mu = 9.2 + efecto_zona_sev - 0.03 * antiguedad_vehiculo
    mu_sev = np.exp(log_mu)

    forma_gamma = 3.0
    costo_total = np.zeros(n_polizas)
    for i in range(n_polizas):
        if num_siniestros[i] > 0:
            siniestros_ind = np.random.gamma(shape=forma_gamma, scale=mu_sev[i] / forma_gamma, size=num_siniestros[i])
            costo_total[i] = np.round(siniestros_ind.sum(), 2)

    df = pd.DataFrame({
        "edad_conductor": edad_conductor,
        "antiguedad_vehiculo": antiguedad_vehiculo,
        "zona_riesgo": zona_riesgo,
        "exposicion": exposicion,
        "num_siniestros": num_siniestros,
        "costo_total": costo_total
    })
    return df

if __name__ == "__main__":
    os.makedirs("./data", exist_ok=True)
    ruta = "./data/insurance_claims.csv"
    df_seguros = generar_cartera_seguros()
    df_seguros.to_csv(ruta, index=False)
    print(f"Cartera generada en {ruta} con {len(df_seguros)} pólizas.")
    print(f"Total de siniestros: {df_seguros['num_siniestros'].sum()}")