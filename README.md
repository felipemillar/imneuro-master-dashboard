# INMNeuro — Master Platform & Dashboard (Flight Evaluation Suite)

[![Vercel Deployment](https://img.shields.io/badge/Vercel-Deployed-success?style=flat-square&logo=vercel)](https://vercel.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Telemetry Frequency](https://img.shields.io/badge/Telemetry-200Hz-059669?style=flat-square)](https://inmneuro.org)

Este repositorio contiene la plataforma interactiva y el informe neuroergonómico integral del **Vuelo de Evaluación Evaluado** desarrollado por **INMNeuro** (*Instituto de Neuroergonomía & Biometría Aeronáutica*).

---

## 🎯 Descripción General
El dashboard procesa y visualiza **4.1 millones de registros de telemetría biométrica y oculométrica continua a 200 Hz** recopilados durante 142.3 minutos de vuelo real. La arquitectura del sistema integra una **Suite de 16 KPIs Neuroergonómicos** distribuidos en 4 dimensiones operacionales:

1. **Carga Cognitiva & Estrés Operativo:** `CL`, `Peak Rate`, `High-CL Duration`.
2. **Foco & Acoplamiento Perceptual:** `CPI`, `Ext/Int Ratio`.
3. **Dinámica Oculométrica e Inatención:** `IBRI`, `FIF`, `Fixation Duration`, `Scan Frequency`.
4. **Eficiencia Fisiológica & Fatiga:** `CEI`, `MCR`, `KC`, `AOI Dwell Time`.

---

## 📊 Componentes y Figuras Diagnósticas
- **Figura 1:** Evolución Cronológica de Carga Cognitiva (`CL`) vs. Percepción Consciente (`CPI`).
- **Figura 2:** Distribución Estadística Intercuartílica (`IQR`) por Fase Operacional.
- **Figura 3:** Matriz Bidimensional de Gestión del Riesgo (`TEM CL × CPI`) con opacidad refinada y libre de etiquetas superpuestas.
- **Figura 4:** Dinámica de Atención Visual por Área de Interés (`AOI Pista` vs. `AOI Panel`).
- **Figura 5:** Índice de Eficiencia Cognitiva (`CEI = CPI / CL`) vs. Demanda Operacional.
- **Figura 6:** Matriz Térmica Consolidada por Fase de Vuelo (`Heatmap` espectral).

---

## 📱 Diseño Responsivo & Tecnología
- **Frontend Pure HTML5 / CSS3 / JS Vanilla** con renderizado acelerado por Plotly.js.
- **Mobile-First Responsive System:** Grillas adaptables (`@media` 992px y 640px) para teléfonos móviles y tablets.
- **Data Embedded:** Autocontenido sin dependencias de backend externas.

---

## 🚀 Despliegue en Vercel
Este repositorio está listo para despliegue automático en Vercel. Simplemente conecta el repositorio a Vercel o utiliza el comando CLI:

```bash
npx vercel --prod
```

© 2026 INMNeuro — Todos los derechos reservados.
