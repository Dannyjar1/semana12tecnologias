# Sistema de Monitoreo de Vibraciones Industriales con Edge Computing

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![IoT](https://img.shields.io/badge/IoT-Edge_Computing-orange.svg)

## 📋 Descripción del Proyecto

Este proyecto implementa un **sistema IoT profesional** que simula un sensor de monitoreo de vibraciones industriales con capacidades de **procesamiento en el borde (Edge Computing)**. 

El sistema demuestra cómo un dispositivo IoT puede tomar decisiones inteligentes localmente para optimizar el uso de ancho de banda, reducir costos de transmisión y generar alertas en tiempo real.

### 🎯 Objetivo

Diseñar e implementar el **modelo de información** de un dispositivo IoT y programar un script en Python que simule su ciclo de vida de datos:

```
Generación → Empaquetado → Tratamiento → Decisión
```

### 🏭 Escenario

**Monitor de Vibraciones para Mantenimiento Predictivo**

- **Aplicación**: Detección temprana de fallas en motores industriales
- **Variables monitoreadas**: 
  - Vibración (mm/s RMS)
  - Frecuencia (Hz)
  - Temperatura (°C)
- **Beneficios**: 
  - Prevención de paradas no programadas
  - Ahorro de costos de reparación
  - Optimización del mantenimiento

## 🏗️ Arquitectura de Datos

### Estructura del Payload JSON

```json
{
  "device_id": "VIB-SENSOR-001",
  "timestamp": 1706394000,
  "timestamp_iso": "2026-01-27T12:00:00Z",
  "sensor_type": "Vibration Monitor",
  "location": {
    "planta": "Planta Industrial Norte",
    "sector": "Línea de Producción A",
    "equipo": "Motor Principal #3"
  },
  "readings": {
    "vibracion": {
      "valor": 2.3,
      "unidad": "mm/s RMS",
      "rango_normal": "0.5-3.5"
    },
    "frecuencia": {
      "valor": 30.2,
      "unidad": "Hz",
      "rango_normal": "28.0-32.0"
    },
    "temperatura": {
      "valor": 52.5,
      "unidad": "°C",
      "rango_normal": "40.0-65.0"
    }
  },
  "status": {
    "nivel_alerta": "NORMAL",
    "descripcion": "Operación dentro de parámetros normales"
  }
}
```

### ✅ ¿Por qué esta estructura?

1. **Metadatos completos**: `device_id`, `timestamp`, `location` permiten:
   - Trazabilidad de datos
   - Correlación temporal
   - Ubicación geográfica/lógica del dispositivo

2. **Unidades explícitas**: Cada lectura incluye su unidad de medida
   - Evita errores de interpretación
   - Facilita integración con sistemas externos
   
3. **Rangos de referencia**: Incluye valores normales de operación
   - Permite validación automática
   - Facilita análisis de anomalías

4. **Estructura jerárquica**: Organización lógica vs. diccionario plano
   - Mejor escalabilidad
   - Más legible para humanos y máquinas

## 🧠 Lógica de Edge Computing

### Algoritmo de Filtrado

El sistema implementa **4 reglas de decisión**:

```python
REGLA 1: Primera lectura → SIEMPRE TRANSMITIR (inicialización)

REGLA 2: Alerta detectada → SIEMPRE TRANSMITIR (crítico)

REGLA 3: Cambio significativo → TRANSMITIR
  - ΔVibración ≥ 0.4 mm/s  O
  - ΔFrecuencia ≥ 0.8 Hz   O
  - ΔTemperatura ≥ 1.5 °C

REGLA 4: Sin cambios → DESCARTAR (ahorro de bandwidth)
```

### 💡 Beneficios del Edge Computing

- **Reducción de ancho de banda**: ~60-70% menos datos transmitidos
- **Ahorro de costos**: Crucial en redes celulares/satelitales
- **Latencia reducida**: Alertas generadas localmente
- **Resiliencia**: Opera independientemente de conectividad cloud

### 📊 Estadísticas en Tiempo Real

El sistema muestra métricas cada 10 lecturas:

```
┌────────────────────────────────────────────┐
│   ESTADÍSTICAS DE EDGE COMPUTING           │
├────────────────────────────────────────────┤
│ Total lecturas generadas: 100             │
│ Lecturas transmitidas: 35 (35.0%)         │
│ Lecturas descartadas: 65 (65.0%)          │
│ Alertas generadas: 3                       │
│ Ahorro de ancho de banda: 65.0%           │
└────────────────────────────────────────────┘
```

## 🚀 Instalación y Uso

### Requisitos

- Python 3.8 o superior
- Sin dependencias externas (solo librería estándar)

### Ejecución

```bash
# Clonar el repositorio
git clone <url-repositorio>
cd semana12actividad2

# Ejecutar el simulador
python sensor_generator.py
```

### Salida Esperada

```
======================================================================
        SISTEMA DE MONITOREO DE VIBRACIONES INDUSTRIALES
                    Edge Computing Habilitado
======================================================================

📍 Dispositivo: VIB-SENSOR-001
📍 Ubicación: Planta Industrial Norte - Línea de Producción A
⏱️  Intervalo de muestreo: 2 segundos

======================================================================
Iniciando monitoreo...

📤 TRANSMITIENDO DATOS
├─ Timestamp: 2026-01-27T12:00:00Z
├─ Vibración: 2.1 mm/s
├─ Frecuencia: 30.5 Hz
├─ Temperatura: 51.2 °C
├─ Nivel Alerta: NORMAL
├─ Razón transmisión: Primera lectura (inicialización)
└─ Tamaño payload: 847 bytes

🔕 DATOS DESCARTADOS (Edge Filtering)
├─ Timestamp: 2026-01-27T12:00:02Z
├─ Vibración: 2.2 mm/s
└─ Razón: Sin cambios significativos (ΔV=0.10 < 0.4)

🔴 ANOMALÍA DETECTADA
├─ Timestamp: 2026-01-27T12:00:04Z
├─ Vibración: 6.8 mm/s
├─ Nivel Alerta: CRITICO
├─ Razón transmisión: Alerta detectada: CRITICO
└─ ⚠️  VIBRACIÓN CRÍTICA: 6.8 mm/s
```

## 📁 Estructura del Proyecto

```
semana12actividad2/
│
├── sensor_generator.py          # Script principal del simulador
├── config.py                     # Constantes y configuración
├── README.md                     # Este archivo
├── requirements.txt              # Dependencias (ninguna)
├── .gitignore                    # Archivos excluidos de Git
│
└── docs/
    └── informe_diseno.md        # Informe técnico completo
```

## 🔧 Configuración

Puedes modificar los parámetros en `config.py`:

```python
# Umbrales de filtrado
VIBRATION_DELTA_THRESHOLD = 0.4  # mm/s
FREQUENCY_DELTA_THRESHOLD = 0.8  # Hz
TEMPERATURE_DELTA_THRESHOLD = 1.5  # °C

# Umbrales de alerta
VIBRATION_ALERT_THRESHOLD = 5.0  # mm/s
TEMPERATURE_ALERT_THRESHOLD = 70.0  # °C

# Intervalo de muestreo
SAMPLING_INTERVAL_SECONDS = 2  # segundos
```

## 📈 Optimización de Datos

### JSON vs. Formatos Binarios

| Formato | Tamaño Típico | Ventajas | Desventajas |
|---------|---------------|----------|-------------|
| **JSON** | ~850 bytes | Legible, universal, fácil debug | Mayor tamaño |
| **CBOR** | ~380 bytes (55% menor) | Binario compacto, tipado | Menos legible |
| **Protocol Buffers** | ~250 bytes (70% menor) | Muy compacto, eficiente | Requiere schema |

### Próximas Mejoras

- [ ] Implementar serialización CBOR
- [ ] Compresión GZIP para transmisión
- [ ] Buffer local con envío batch
- [ ] Firma digital para seguridad

## 🎓 Valor Académico

Este proyecto demuestra:

✅ **Modelo de Información Profesional**: No solo números, sino datos con contexto  
✅ **Edge Computing Real**: Decisiones inteligentes en el dispositivo  
✅ **Optimización de Recursos**: Reducción medible de ancho de banda  
✅ **Código Profesional**: Type hints, documentación, arquitectura clara  
✅ **Análisis Crítico**: Comprensión de trade-offs (JSON vs. binario)  

## 👨‍💻 Autor

**Proyecto de Tecnologías Emergentes - UIDE**  
Ciclo VIII - Enero 2026

## 📄 Licencia

MIT License - Uso educativo

---

**💡 Recuerda**: En IoT profesional, un dato sin metadatos es basura inservible.
