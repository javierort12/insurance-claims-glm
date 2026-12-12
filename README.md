# Tarificación y Severidad de Siniestros con Modelos Lineales Generalizados (GLM)

## 📌 Objetivo del Proyecto
Modelar de forma independiente la **frecuencia** (número de reclamaciones) y la **severidad** (costo promedio por reclamación) de una cartera de seguros automotrices mediante Modelos Lineales Generalizados (GLM Poisson y Gamma) para estimar la **Prima Pura de Riesgo** de cada asegurado.

## 📂 Estructura del Repositorio
* `data/`: Contiene el archivo `insurance_claims.csv`.
* `docs/marco_teorico.md`: Justificación actuarial, formulación matemática de los GLM y metodología.
* `src/01_generar_datos.py`: Script reproducible que genera la cartera sintética de pólizas y siniestros.
* `src/02_modelo_glm.py`: Ajusta los modelos Poisson y Gamma, calcula la prima pura y genera gráficas de resultados.
* `requirements.txt`: Librerías y versiones exactas.

## ⚙️ Requisitos del Entorno
* Python 3.10 o superior.
* Dependencias listadas en `requirements.txt` (`pandas`, `numpy`, `statsmodels`, `matplotlib`, `seaborn`).

## 🚀 Instrucciones de Ejecución Paso a Paso
1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/TU_USUARIO/insurance-claims-glm.git](https://github.com/TU_USUARIO/insurance-claims-glm.git)
   cd insurance-claims-glm