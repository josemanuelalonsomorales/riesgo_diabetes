# 🍎 Simulador de Riesgo - Diabetes

Este proyecto es una aplicación interactiva desarrollada con **Streamlit** que permite evaluar en tiempo real el riesgo de **hipoglucemia** e **hiperglucemia** en niños y adultos, tomando en cuenta los niveles de glucosa en sangre y la alimentación registrada.

👉 La aplicación está disponible en línea en:  
[https://riesgodiabetes.streamlit.app/](https://riesgodiabetes.streamlit.app/)

---

## 🚀 Funcionalidades principales

- Evaluación de riesgo de **glucosa en sangre antes y después de comer**.
- Diferenciación de rangos de referencia entre **niños** y **adultos**.
- Detección de riesgos de:
  - ✅ Rango saludable
  - ⚠️ Hipoglucemia
  - ⚠️ Hiperglucemia
- Registro de **alimentos consumidos** con cálculo automático de carbohidratos.
- Recomendaciones según el riesgo detectado.

---

## 📂 Estructura del proyecto

- `app.py` → Código principal de la aplicación (el que compartiste).
- `food.csv` → Base de datos con alimentos, sus unidades, cantidades de referencia y carbohidratos asociados.
