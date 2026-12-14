<p align="center"><a href="../README.md">Português</a> · <a href="README.en.md">English</a> · <a href="README.es.md">Español</a></p>

<div align="center">
  <a href="https://credit-risk-analyzer-jevpwhgkvoz8cdznzp9pjn.streamlit.app/">
    <img src="https://img.shields.io/badge/LIVE_DEMO-FF4695?style=for-the-badge&logo=streamlit&logoColor=black" alt="Live Demo"/>
  </a>
</div>

# Credit Risk Analyzer ♡

Proyecto educativo de ciencia de datos con simulador interactivo de riesgo de crédito, regresión logística e interfaz rosa y negra en Streamlit.

**Aviso:** datos totalmente sintéticos, sin información de clientes reales ni de empresas empleadoras. Las probabilidades y métricas no son válidas para decisiones reales de crédito.

## Funcionalidades

- Escenarios ficticios de ingresos, proporción de deuda e impagos.
- Visualización interactiva de la probabilidad simulada.
- Curva ROC, matriz de confusión, exactitud, precisión y sensibilidad.
- Vista previa y exportación CSV de 2.000 registros sintéticos.
- Pruebas automatizadas con GitHub Actions.

## Metodología y resultados

NumPy genera los datos con semilla 42. La variable objetivo se simula con una relación logística arbitraria entre la proporción de deuda y los retrasos de pago. Los ingresos por sí solos no son una característica del modelo. Se utiliza una división estratificada de 75% para entrenamiento y 25% para prueba. La estandarización se ajusta únicamente en el conjunto de entrenamiento, dentro de un pipeline de regresión logística. El umbral ilustrativo es 0,5.

| Métrica | Ejecución local |
|---|---:|
| Exactitud | 0,754 |
| ROC-AUC | 0,828 |
| Precisión | 0,736 |
| Sensibilidad | 0,726 |

El conjunto de prueba contiene 500 registros. Matriz de confusión: `[[210, 60], [63, 167]]` (filas reales, columnas predichas; orden 0, 1). Las versiones de las bibliotecas pueden producir pequeñas diferencias. Los resultados solo describen datos sintéticos.

## Ejecución local

Se recomienda Python 3.11. Desde la raíz del repositorio, con un entorno virtual:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Consulta las instrucciones para Windows en el [README en portugués](../README.md). Para las pruebas, instala `pytest` y ejecuta `python -m pytest -q`.

## Estructura

- `app.py`: panel interactivo (interfaz en portugués).
- `src/model.py`: datos sintéticos, entrenamiento y simulación.
- `tests/`: pruebas automatizadas.
- `.streamlit/`: tema visual.
- `.github/workflows/`: integración continua.

## Consideraciones finales

Este proyecto tiene fines educativos y utiliza datos
sintéticos para demostrar la aplicación de modelos
estadísticos y aprendizaje automático en el análisis
del riesgo de crédito.

El modelo no debe utilizarse para tomar decisiones
reales de crédito.

Referencias: [scikit-learn](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression) · [Streamlit](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app)
