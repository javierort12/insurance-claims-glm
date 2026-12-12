# Documento Teórico y Metodológico: Tarificación Actuarial mediante GLM

## 1. El Porqué (Problemática y Contexto)
En la industria aseguradora, fijar una tarifa única para todos los clientes genera selección adversa: los conductores de bajo riesgo abandonan la compañía por tarifas caras, mientras que los de alto riesgo se concentran en la cartera, provocando pérdidas técnicas. Los datos de siniestros presentan características que impiden usar regresión lineal ordinaria (MCO): exceso de ceros, conteos discretos y distribuciones de costos altamente asimétricas a la derecha.

## 2. El Para Qué (Objetivo e Impacto)
El objetivo es estimar la **Prima Pura de Riesgo** ($PP$) diferenciada por perfil de riesgo (edad del conductor, antigüedad del vehículo y zona geográfica). Esto permite a la aseguradora cobrar una tarifa técnicamente justa y suficiente para cubrir las pérdidas esperadas, manteniendo la solvencia y competitividad comercial.

## 3. El Cómo (Fundamento Matemático y Metodología)

### 3.1. Descomposición Frecuencia-Severidad
La prima pura se define como el producto de la frecuencia esperada y la severidad esperada:
$$E[S] = E[N] \cdot E[X]$$
Donde $N$ es el número de siniestros y $X$ es el costo individual de cada siniestro.

1. **Modelo de Frecuencia (GLM Poisson con enlace logarítmico):**
   Se modela el conteo de siniestros incorporando el tiempo de exposición al riesgo ($e_i$) como *offset*:
   $$\ln(\lambda_i) = \ln(e_i) + \beta_0 + \sum_{j=1}^{p} \beta_j x_{ij}$$
   Donde $N_i \sim \text{Poisson}(\lambda_i)$.

2. **Modelo de Severidad (GLM Gamma con enlace logarítmico):**
   Condicionado a que ocurrió al menos un siniestro ($N_i > 0$), el costo promedio se modela con una distribución Gamma (adecuada para valores positivos y asimétricos):
   $$\ln(\mu_i) = \gamma_0 + \sum_{j=1}^{p} \gamma_j x_{ij}$$

### 3.2. Metodología Paso a Paso
1. **Generación de Cartera:** Simulación de 5,000 pólizas con exposiciones anuales variables entre 0.1 y 1.0 años.
2. **Ajuste Estadístico:** Estimación por Máxima Verosimilitud (MLE) usando `statsmodels`.
3. **Cálculo de Tarifa:** Predicción de $\hat{\lambda}_i$ (anualizada con $e=1$) y $\hat{\mu}_i$ para obtener la prima pura $\widehat{PP}_i = \hat{\lambda}_i \cdot \hat{\mu}_i$.