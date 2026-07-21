# Manual Gráfico — Dashboard IMNeuro V14

> **Propósito**: Este documento describe la estructura visual (esqueleto) del dashboard IMNeuro. No se centra en los datos sino en la **arquitectura de componentes, layouts y patrones de cada sección**. Está diseñado para ser consumido por un agente que construirá las métricas finales de cada estudio.

---

## 1. Arquitectura General del Dashboard

### 1.1 Layout Raíz

El dashboard es un **Single Page Application (SPA)** construido con React 18 embebido en un archivo HTML monolítico. Utiliza JSX pre-compilado (Babel transform).

```
┌──────────────────────────────────────────────────────┐
│                   AppTabs (raíz)                     │
│                                                      │
│  ┌──────────┐  ┌───────────────────────────────────┐ │
│  │          │  │  Segmented Control (top bar)       │ │
│  │          │  │  [Sesión 1: Cabina | Sesión 2: …] │ │
│  │ Sidebar  │  ├───────────────────────────────────┤ │
│  │  (260px) │  │                                   │ │
│  │  fixed   │  │         <main> Content            │ │
│  │          │  │    Renderiza UG o UG_S2 según     │ │
│  │          │  │    la sesión activa                │ │
│  │          │  │                                   │ │
│  │          │  │                                   │ │
│  └──────────┘  └───────────────────────────────────┘ │
└──────────────────────────────────────────────────────┘
```

**CSS clave:**
- `.app` → `display: flex; min-height: 100vh`
- `.sidebar` → `width: 260px; position: fixed; top:0; left:0; bottom:0`
- `.main` → `margin-left: 260px; flex:1; padding: 32px; max-width: 1400px`

---

### 1.2 Componente `AppTabs` — Controlador de Sesiones

`AppTabs` es el componente raíz. Gestiona:

| Estado | Tipo | Función |
|--------|------|---------|
| `sesion` | `1 \| 2` | Sesión activa (Cabina vs Ruta en Vivo) |
| `activeTabS1` | `string` | Tab activo en Sesión 1 |
| `activeTabS2` | `string` | Tab activo en Sesión 2 |
| `filterVal` | `"ALL" \| "I09" \| "I10"` | Filtro operacional por terminal |

**Renderizado condicional:**
```
sesion === 1 → <UG activeTab={activeTabS1} filter={filterVal} />
sesion === 2 → <UG_S2 activeTab={activeTabS2} filter={filterVal} />
```

---

## 2. Sidebar — Estructura de Navegación

### 2.1 Anatomía del Sidebar

```
┌─────────────────────┐
│  [Logo NeuroMIN Lab] │   ← .sidebar-brand (img base64)
│                      │
│  CABINA CONTROLADA   │   ← secLabel (uppercase, 11px)
│  ─────────────────── │
│  ● Panel Ejecutivo   │   ← .nav-item (.active con ::before)
│    Análisis GSR      │
│    Fricción IAT      │
│    Atención Visual   │
│    Biomarcadores FR  │
│    Ficha Individual  │
│    Comparador        │
│                      │
│  FILTRO OPERACIONAL  │   ← gFilter (select dropdown)
│  [Consolidado ▼    ] │
│                      │
│  [Logo Buses VULE]   │   ← .sidebar-footer (SVG base64)
│  Estudio VULE N=39   │
│  Versión 5.0         │
└─────────────────────┘
```

### 2.2 Definición de Menús

Cada sesión define su propio array de menú:

**Sesión 1 (`menuS1`):**
```javascript
[
  {id:"macro",     label:"Panel Ejecutivo"},
  {id:"gsr",       label:"Análisis GSR"},
  {id:"iat",       label:"Fricción IAT"},
  {id:"et-saliencia", label:"Atención Visual"},
  {id:"emociones-avanzado", label:"Biomarcadores FR"},
  {id:"individual", label:"Ficha Individual"},
  {id:"comparador", label:"Comparador"}
]
```

**Sesión 2 (`menuS2`):**
```javascript
[
  {id:"macro",   label:"Panel Ejecutivo"},
  {id:"CL",      label:"Carga Cognitiva"},
  {id:"CPI",     label:"Percepción (CPI)"},
  {id:"CRUCES",  label:"Análisis Cruzado"},
  {id:"CDA",     label:"Sustentabilidad"},
  {id:"FICHA",   label:"Ficha Individual"},
  {id:"COMP",    label:"Comparador"}
]
```

### 2.3 Estilo del Nav Item Activo

```css
.nav-item.active {
    background: rgba(0, 0, 0, 0.2);
    color: #ffffff;
    position: relative;
    border-radius: 6px;
}
.nav-item.active::before {
    /* Barra lateral blanca indicadora */
    content: '';
    position: absolute;
    left: 0; top: 15%; bottom: 15%;
    width: 3px;
    background: #ffffff;
    border-radius: 0 3px 3px 0;
}
```

---

## 3. Segmented Control — Selector de Sesión

Barra fija en la parte superior (fuera del sidebar):

```
┌──────────────────────────────────────────────────┐
│      [ Sesión 1: Cabina  |  Sesión 2: Ruta ]     │
│         ^^^^^^^^^^^^^^^^^^^                      │
│         Indicator verde (#007A53) se desplaza    │
│         con transform: translateX(0|100%)        │
└──────────────────────────────────────────────────┘
```

**CSS clave:**
```css
.session-tabs-bar { position: fixed; top:0; left:260px; right:0; height:52px; z-index:99; }
.segmented-control { display:flex; background:#f1f5f4; border-radius:8px; padding:3px; }
.segmented-indicator { background:#007A53; transition: transform 0.3s; }
.segmented-btn.active { color: #fff; }
```

---

## 4. Sistema de Design Tokens (CSS Variables)

```css
:root {
  --bg-primary:     #ffffff;
  --bg-secondary:   #f8faf9;
  --bg-tertiary:    #f1f5f4;
  --border:         #e2e8f0;
  --border-light:   #f0f0f0;
  --text-primary:   #1e293b;
  --text-secondary: #475569;
  --text-muted:     #9ca3af;
  --accent-blue:    #007A53;       /* Verde corporativo VULE */
  --accent-red:     #dc2626;
  --accent-green:   #10b981;
  --accent-amber:   #d97706;
  --shadow-sm:      0 1px 2px rgba(0,0,0,.05);
  --shadow-md:      0 1px 3px rgba(0,0,0,.08), 0 1px 2px rgba(0,0,0,.04);
  --radius:         8px;
  --radius-lg:      12px;
  --font:           "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
}
```

### 4.1 Paleta de Colores Semántica

| Contexto | Color | Variable | Uso |
|----------|-------|----------|-----|
| Favorable / Low | `#10b981` | `--accent-green` | CL bajo, riesgo bajo, convergente |
| Precaución / Medium | `#d97706` | `--accent-amber` | CL medio, foco interno, observación |
| Crítico / High | `#dc2626` | `--accent-red` | CL alto, riesgo fatal, divergente |
| Corporativo | `#007A53` | `--accent-blue` | Sidebar, botones, acentos generales |
| Severo | `#be185d` | (inline) | Peak extremo, degradación severa |

---

## 5. Componentes Reutilizables (Building Blocks)

### 5.1 `Pu` — Stat Card con Módulo (Panel Ejecutivo)

Tarjeta de KPI con badge de módulo coloreado. Usada exclusivamente en el **Panel Ejecutivo**.

```
┌─────────────────────────┐
│  [LAT]                  │   ← .stat-module (badge: gsr|lat|et|sal|fr)
│  CARGA COGNITIVA (MED)  │   ← .stat-label (11px uppercase)
│  0.374                  │   ← .stat-value (28px bold)
│  Riesgo > 5.0%          │   ← .stat-sub (11px muted)
└─────────────────────────┘
```

**Props:**
```javascript
Pu({ module, label, value, unit, sub })
// module: "gsr" | "lat" | "et" | "sal" | "fr" → color del badge
```

**Layout contenedor:**
```css
.stats-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; }
```

---

### 5.2 `StatCard` — Tarjeta de Estadística Simple

Versión simplificada sin badge de módulo. Usada en **Ficha Individual**.

```
┌─────────────────────────┐
│  CL MEDIANA             │   ← label
│  0.374                  │   ← value + unit
│  Pob: 0.341             │   ← sub
└─────────────────────────┘
```

**Props:** `{ label, value, unit, sub }`

---

### 5.3 `ChartCard` — Contenedor de Gráfico/Contenido

Wrapper genérico para cualquier contenido analítico. Incluye título, subtítulo y botón "i" (info).

```
┌─────────────────────────────────────┐
│  Título del Análisis            (i) │   ← header con info button
│  Subtítulo descriptivo              │
│  ─────────────────────────────────  │
│                                     │
│        [ Contenido libre ]          │   ← children
│                                     │
└─────────────────────────────────────┘
```

**Props:** `{ title, subtitle, children }`  
**CSS:** `.chart-card` → `background:#fff; border:1px solid var(--border); border-radius:8px; padding:20px`

---

### 5.4 `Histogram` — Gráfico de Barras Verticales

Visualización de distribución por categorías con barras proporcionales.

```
                 N
      N          │
      │    N     │
   N  │    │     │
   │  │    │     │    N
   │  │    │     │    │
  ─┼──┼────┼─────┼────┼──
  Low Med  High  Peak Otro
  39% 25%  15%   12%  9%     ← pct labels opcionales
```

**Props:**
```javascript
Histogram({ title, subtitle, bins })
// bins: [{ label, n, pct, color }]
```

**Comportamiento:** La altura de cada barra es proporcional a `n/maxN × 100%`, con mínimo de 4px. Animación: `transition: height 0.6s ease`.

---

### 5.5 `HBarChart` — Gráfico de Barras Horizontales

Comparación visual lado a lado con labels y valores numéricos.

```
       I09 ██████████████████████  0.341
       I10 ████████████████         0.288
```

**Props:**
```javascript
HBarChart({ title, items, maxVal })
// items: [{ label, val, display, color }]
// maxVal: valor máximo para escala (opcional)
```

---

### 5.6 `SegmentTable` — Tabla de Segmentación

Tabla de datos con header coloreado, envuelta en un `ChartCard`.

```
┌─────────────────────────────────────────────┐
│  Segmentación por Terminal              (i) │
│  Segmentación poblacional                   │
│  ┌──────────┬────┬─────────┬───────────┐   │
│  │ TERMINAL │ N  │ CL MED. │ RISK SCORE│   │
│  ├──────────┼────┼─────────┼───────────┤   │
│  │ I09      │ 21 │ 0.341   │ 1.22% ●   │   │
│  │ I10      │ 17 │ 0.288   │ 2.00% ●   │   │
│  └──────────┴────┴─────────┴───────────┘   │
└─────────────────────────────────────────────┘
```

**Props:**
```javascript
SegmentTable({ title, rows, cols })
// cols: ["TERMINAL", "N", "CL MEDIANA", ...]
// rows: [["I09", 21, "0.341", {val:"1.22%", color:"#10b981"}], ...]
// Celdas pueden ser string o {val, color} para coloración condicional
```

---

### 5.7 `SegBar` — Barra de Segmentación Tricolor

Barra horizontal dividida en tres zonas de color (Low/Medium/High).

```
████████████████████░░░░░░░░░██████
   Low (verde)     Med (amber) High (rojo)
```

**Props:** `{ low, med, high, h }` → porcentajes, `h` es la altura CSS.

---

### 5.8 `Legend` — Leyenda Tricolor

Leyenda horizontal con indicadores de color:
```
  ■ Low (≤0.3)    ■ Medium    ■ High (≥0.7)
```

---

## 6. Estructura de Pestañas — Sesión 2 (UG_S2)

Cada pestaña sigue un **patrón compositivo** basado en los bloques de §5. A continuación el esqueleto de cada una:

### 6.1 Tab `macro` → `RenderMacro` — Panel Ejecutivo

**Patrón:** Header + Grid de Pu Cards

```
┌─ page-header ──────────────────────────────────────┐
│  Panel Ejecutivo de Ruta                            │
│  Resumen directivo · N=38 conductores testados.     │
└─────────────────────────────────────────────────────┘

┌─ stats-grid (5 columnas) ──────────────────────────┐
│  [Pu LAT]   [Pu ET]    [Pu GSR]   [Pu SAL]   [Pu LAT] │
│  CL Med     CPI Med    Riesgo     Sust.Avg   Muestra   │
└─────────────────────────────────────────────────────┘
```

**Variables poblacionales usadas:** `popCL`, `popCPI`, `popRisk`, `popEf` (del scope padre, calculados con mediana y media).

---

### 6.2 Tab `CL` → `RenderCL` — Carga Cognitiva

**Patrón:** Header + Histogramas + Tablas de segmentación + HBarCharts

```
┌─ page-header ──────────────────────────────────────┐
│  Panel Cognitive Load (CL)                          │
│  Distribución del esfuerzo mental · N=38            │
└─────────────────────────────────────────────────────┘

[Histogram] Distribución por Zona de Carga Cognitiva
            bins: Low(≤0.3) / Medium(0.3-0.7) / High(≥0.7) / Peak(>0.7)

[Histogram] Distribución Poblacional Time-in-Band CL
            bins: Low / Medium / High

[SegmentTable] Segmentación por Terminal
               cols: TERMINAL | N | CL MEDIANA | % LOW | % HIGH | RISK SCORE

[HBarChart] CL Mediana por Terminal
            items: I09 vs I10

[SegmentTable] Segmentación por Banda Etaria (BER)
               cols: BANDA | N | CL MEDIO | CPI MEDIO | RIESGO | RISK SCORE

[HBarChart] Risk Score por Banda Etaria
```

---

### 6.3 Tab `CPI` → `RenderCPI` — Percepción (CPI)

**Patrón:** Header + Histograma + Tablas + HBarCharts + Insight Card

```
┌─ page-header ──────────────────────────────────────┐
│  Panel Conscious Perception Index (CPI)             │
│  Orientación del foco atencional · Internal vs Ext  │
└─────────────────────────────────────────────────────┘

[Histogram] Distribución del Foco Atencional
            bins: Interno(<0.5) / Externo(>0.5) / Cruce Fatal

[SegmentTable] CPI por Terminal

[HBarChart] CPI Medio por Terminal

[SegmentTable] CPI por Banda Etaria

[HBarChart] CPI Medio por Banda Etaria

[ChartCard - Insight] Hallazgo: Predominancia de Atención Interna
    ┌──────────────────────────────────────┐
    │  ┌──────────┐   ┌──────────┐        │
    │  │  71.8%   │   │    4     │        │  ← Big numbers en cajas
    │  │ Foco Int │   │ Pilotos  │        │
    │  └──────────┘   └──────────┘        │
    └──────────────────────────────────────┘
```

**Nota:** El insight card usa un layout flex con dos "big number boxes" centrados. Es un componente ad-hoc, no reutilizable.

---

### 6.4 Tab `CRUCES` → `RenderCruces` — Análisis Cruzado

**Patrón:** Header + Tablas comparativas + HBarCharts + Tabla de convergencia

```
┌─ page-header ──────────────────────────────────────┐
│  Análisis Cruzado Operacional                       │
│  Cruces entre variables demográficas y biométricas  │
└─────────────────────────────────────────────────────┘

[ChartCard + Table] Terminal I09 vs I10 · Perfil Comparativo
                    cols: TERMINAL | N | EDAD | EXP | ANTIGÜEDAD | CL | RISK

[HBarChart] Risk Score por Terminal

[ChartCard + Table] Banda Etaria de Riesgo (BER)
    + Alert box rojo con hallazgo:
    ┌─────────────────────────────────────┐
    │ ▎ Hallazgo: El grupo Medio...       │  ← border-left rojo
    └─────────────────────────────────────┘

[HBarChart] Risk Score por Banda Etaria

[ChartCard + Table] Convergencia Biométrica S1 ↔ S2
                    cols: BANDA | GSR-VOL | RANK S1 | RISK S2 | RANK S2 | CONVERGENCIA
                    CONVERGENCIA coloreada: verde=Convergente, rojo=Divergente, amber=Parcial
```

---

### 6.5 Tab `CDA` → `RenderCDA` — Sustentabilidad

**Patrón:** Header + Histograma + HBarChart + Lista detallada de categorías

```
┌─ page-header ──────────────────────────────────────┐
│  Sustentabilidad Atencional (CDA)                   │
│  Curva de Decaimiento Atencional                    │
└─────────────────────────────────────────────────────┘

[Histogram] Distribución de Categorías CDA
            bins: Degradación severa / moderada / leve / Estable / Mejora

[HBarChart] Distribución CDA · Gráfico

[ChartCard] Distribución por Categoría de Decaimiento
    Per cada categoría:
    ┌─────────────────────────────────────────────┐
    │ ▎ Degradación severa           2  (5%)      │
    │   Rango: > 1.15 · Descanso obligatorio      │
    │──────────────────────────────────────────────│
    │ ▎ Estable                      15 (39%)     │
    │   Rango: 0.95–1.05 · Sin intervención       │
    └─────────────────────────────────────────────┘
    La barra lateral (▎) tiene el color de la categoría.
```

---

### 6.6 Tab `FICHA` → `RenderFicha` — Ficha Individual

**Patrón:** Header + Selector + Info chips + Dictamen + StatCards + SegBar + KPI Table

```
┌─ page-header ──────────────────────────────────────┐
│  Ficha Individual · Sesión 2                        │
│  Perfil neurocognitivo detallado por conductor      │
└─────────────────────────────────────────────────────┘

[ChartCard] Selección de Sujeto
            <select> con todos los conductores

[Info Chips] Terminal | Edad | Banda Etaria | Rank Riesgo
    ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
    │ Terminal │ │  Edad    │ │  BER     │ │  Rank    │
    │   I09    │ │   45     │ │  Medio   │ │  #3/38   │
    └──────────┘ └──────────┘ └──────────┘ └──────────┘

[Dictamen] Banner coloreado con clasificación paramétrica
    ┌─────────────────────────────────────────────┐
    │ ▎ Dictamen Paramétrico: [ CRÍTICO ]         │  ← rojo
    │   Requiere intervención inmediata           │
    └─────────────────────────────────────────────┘
    Colores: APTO=#10b981 | OBSERVACIÓN=#d97706 | CRÍTICO=#dc2626

[stats-grid (4 cols)] CL MEDIANA | % HIGH | CPI MEDIO | RISK SCORE
                      Cada StatCard muestra valor individual + "Pob: X"

[ChartCard] Time-in-Band CL Individual
            SegBar con % Low/Med/High + labels

[ChartCard + Table] Detalle de KPIs y Evaluación vs Población
    cols: KPI | VALOR | MEDIANA POB. | DESVIACIÓN % | ●(semáforo)
    Semáforo: verde (<25%) | amber (<50%) | rojo (≥50%)
```

---

### 6.7 Tab `COMP` → `RenderComparador` — Comparador Analítico

**Patrón:** Header + Driver Selector + Tabla comparativa O Empty State

```
┌─ page-header ──────────────────────────────────────┐
│  Comparador Analítico                               │
│  Comparación lado a lado de hasta 3 conductores     │
└─────────────────────────────────────────────────────┘

[driver-selector]
    ┌──────────────────────────────────────────────┐
    │  Selecciona hasta 3:  [+ Añadir conductor ▼] │
    │  [Badge: Nombre ✕] [Badge: Nombre ✕]         │
    └──────────────────────────────────────────────┘

SI hay conductores seleccionados:
[ChartCard + Table] Tabla Comparativa de KPIs
    cols: KPI | MEDIANA POB. | Conductor1 | Conductor2 | Conductor3
    Cada celda incluye:
      ●(semáforo) valor
      ±desviación% (rojo si + / verde si -)

SI NO hay conductores:
[ChartCard - Empty State]
    ┌──────────────────────────────┐
    │           ⚖                  │  ← emoji balanza (40px)
    │  Selecciona conductores     │
    │  del menú para compararlos  │
    └──────────────────────────────┘
```

**KPIs del comparador:**
```javascript
[
  "CL Mediana", "CL % Low", "CL % Medium", "CL % High",
  "CPI Medio", "Risk Score", "Eficiencia", "Max CL"
]
```

---

## 7. Estructura de Pestañas — Sesión 1 (UG)

La Sesión 1 sigue exactamente los mismos patrones visuales pero con métricas diferentes. Su componente `UG` está pre-compilado (minificado), pero utiliza los mismos building blocks:

| Tab ID | Label | Componentes principales |
|--------|-------|------------------------|
| `macro` | Panel Ejecutivo | `Pu` stat cards (GSR, Latencia, Saliencia, Muestra, etc.) |
| `gsr` | Análisis GSR | Recharts (AreaChart, BarChart), ChartCards, Tables |
| `iat` | Fricción IAT | Tables de preguntas, BarCharts horizontales |
| `et-saliencia` | Atención Visual | Tables de métricas ET, segmentaciones |
| `emociones-avanzado` | Biomarcadores FR | Métricas de Facial Recognition, FR por zona |
| `individual` | Ficha Individual | Selector + StatCards + Dictamen + KPI Table |
| `comparador` | Comparador | Driver selector + Comparison table |

---

## 8. Patrones de Composición — Receta por Pestaña

### Patrón A: Panel Ejecutivo
```
page-header + stats-grid(Pu × N)
```

### Patrón B: Panel Analítico (CL, CPI, CDA)
```
page-header
+ Histogram(distribución principal)
+ Histogram(distribución secundaria)          [opcional]
+ SegmentTable(por terminal)
+ HBarChart(comparación terminal)
+ SegmentTable(por banda etaria)
+ HBarChart(comparación BER)
+ ChartCard(insight/hallazgo)                  [opcional]
```

### Patrón C: Análisis Cruzado
```
page-header
+ ChartCard+Table(comparación dimensional A vs B)
+ HBarChart(visualización)
+ ChartCard+Table(segmentación demográfica)
+ Alert(hallazgo)
+ HBarChart
+ ChartCard+Table(convergencia)
```

### Patrón D: Ficha Individual
```
page-header
+ ChartCard(selector <select>)
+ InfoChips(flex row con metadata)
+ DictamenBanner(APTO | OBSERVACIÓN | CRÍTICO)
+ stats-grid(StatCard × 4)
+ ChartCard(SegBar time-in-band)
+ ChartCard+Table(KPIs + semáforo vs población)
```

### Patrón E: Comparador
```
page-header
+ driver-selector(select + badge chips)
+ IF selDrivers.length > 0:
    ChartCard+Table(KPIs comparativos con semáforo)
  ELSE:
    ChartCard(empty state con emoji centrado)
```

---

## 9. Estilos de Tablas de Datos

### 9.1 Header de Tabla

```javascript
const thS = {
  textAlign: "center",
  padding: "10px 8px",
  borderBottom: "2px solid #e2e8f0",
  fontSize: "11px",
  fontWeight: 700,
  textTransform: "uppercase",
  color: "#9ca3af",
  letterSpacing: "0.5px"
};
```

### 9.2 Celda de Tabla

```javascript
const tdS = {
  textAlign: "center",
  padding: "10px 8px",
  fontSize: "13px",
  color: "#475569"
};
```

### 9.3 Coloración Condicional por Semáforo

```javascript
// Desviación < 25% → verde (#10b981)
// Desviación < 50% → amber (#d97706)
// Desviación ≥ 50% → rojo  (#dc2626)
const cStatus = Math.abs(dev) < 25 ? "verde" : (Math.abs(dev) < 50 ? "amarillo" : "rojo");
```

### 9.4 Tabla CSS Nativa (`.data-table`)

Para tablas que usan la clase CSS en vez de inline styles:
```css
.data-table th { font-size:10px; uppercase; letter-spacing:0.5px; }
.data-table td { padding:10px 12px; }
.data-table tr:hover td { background: var(--bg-secondary); }
```

---

## 10. Animaciones y Transiciones

| Elemento | Animación |
|----------|-----------|
| Tabs switch | `animation: fadeIn 0.3s ease` en `<main>` |
| Tab content | `.fade-in` → `animation: fadeIn 0.3s ease forwards` |
| Histogram bars | `transition: height 0.6s ease` |
| HBar chart | `transition: width 0.6s ease` |
| Stat card hover | `transform: translateY(-1px); box-shadow: premium` |
| Segmented control | `transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1)` |
| Info button hover | `transform: scale(1.1)` |

```css
@keyframes fadeIn {
  0%   { opacity: 0; transform: translateY(8px); }
  100% { opacity: 1; transform: translateY(0); }
}
```

---

## 11. Responsive Breakpoints

```css
@media (max-width: 1280px) {
  .stats-grid { grid-template-columns: repeat(3, 1fr); }
}
@media (max-width: 900px) {
  .sidebar { display: none; }
  .main { margin-left: 0; }
  .stats-grid { grid-template-columns: repeat(2, 1fr); }
  .chart-grid { grid-template-columns: 1fr; }
}
```

---

## 12. Flujo de Datos — Cómo Inyectar Nuevas Métricas

Para agregar un nuevo estudio, el agente debe:

1. **Definir el menú** en `AppTabs` → agregar entrada en `menuS1` o `menuS2`
2. **Crear el componente Render** → función `RenderNuevoTab` usando los building blocks
3. **Agregar al router** → en `UG_S2` (o `UG`), agregar caso en el ternario:
   ```javascript
   activeTab==="NUEVO" ? m.jsx(RenderNuevoTab,{}) :
   ```
4. **Inyectar los datos** → agregar al objeto `s2Data` y extraer variables en `UG_S2`
5. **Usar la paleta semántica** → verde=favorable, amber=precaución, rojo=crítico

### Ejemplo mínimo de nueva pestaña:

```javascript
const RenderNuevoTab = () => m.jsxs("div", {className:"tab-content fade-in", children:[
    // 1. Header
    m.jsxs("div", {className:"page-header", children:[
        m.jsx("h2", {children:"Título del Análisis"}),
        m.jsx("p", {children:"Subtítulo descriptivo · N=" + n + " conductores"})
    ]}),
    // 2. Distribución
    Histogram({title:"...", subtitle:"...", bins:[
        {label:"Cat A", n:10, pct:"26%", color:"#10b981"},
        {label:"Cat B", n:20, pct:"53%", color:"#d97706"},
        {label:"Cat C", n:8,  pct:"21%", color:"#dc2626"}
    ]}),
    // 3. Segmentación
    SegmentTable({title:"...", rows:[...], cols:[...]}),
    // 4. Gráfico comparativo
    HBarChart({title:"...", items:[...], maxVal:100})
]});
```
