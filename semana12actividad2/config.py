"""
Configuración del Sistema de Monitoreo de Vibraciones Industriales
Este archivo contiene las constantes y parámetros de configuración para el sensor IoT.
"""

# ============================================
# METADATOS DEL DISPOSITIVO
# ============================================
DEVICE_ID = "VIB-SENSOR-001"
SENSOR_TYPE = "Vibration Monitor"
LOCATION = {
    "planta": "Planta Industrial Norte",
    "sector": "Línea de Producción A",
    "equipo": "Motor Principal #3",
    "coordenadas": {"latitud": -0.1807, "longitud": -78.4678}  # Quito, Ecuador
}

# ============================================
# PARÁMETROS DE MUESTREO
# ============================================
SAMPLING_INTERVAL_SECONDS = 2  # Intervalo entre lecturas (en segundos)

# ============================================
# RANGOS NORMALES DE OPERACIÓN
# ============================================
# Vibración (amplitud en mm/s RMS)
VIBRATION_NORMAL_MIN = 0.5
VIBRATION_NORMAL_MAX = 3.5
VIBRATION_NORMAL_MEAN = 2.0
VIBRATION_NOISE_STDDEV = 0.3

# Frecuencia (en Hz)
FREQUENCY_NORMAL_MIN = 28.0
FREQUENCY_NORMAL_MAX = 32.0
FREQUENCY_NORMAL_MEAN = 30.0
FREQUENCY_NOISE_STDDEV = 0.5

# Temperatura (en grados Celsius)
TEMPERATURE_NORMAL_MIN = 40.0
TEMPERATURE_NORMAL_MAX = 65.0
TEMPERATURE_NORMAL_MEAN = 52.0
TEMPERATURE_NOISE_STDDEV = 1.5

# ============================================
# UMBRALES PARA EDGE COMPUTING
# ============================================
# Delta mínimo para considerar cambio significativo
# (si el cambio es menor, se descarta el dato para ahorrar ancho de banda)
VIBRATION_DELTA_THRESHOLD = 0.4  # mm/s
FREQUENCY_DELTA_THRESHOLD = 0.8  # Hz
TEMPERATURE_DELTA_THRESHOLD = 1.5  # °C

# ============================================
# UMBRALES DE ALERTA
# ============================================
# Vibración crítica que indica posible falla
VIBRATION_ALERT_THRESHOLD = 5.0  # mm/s (más del doble del normal)

# Temperatura crítica
TEMPERATURE_ALERT_THRESHOLD = 70.0  # °C

# Frecuencia fuera de rango
FREQUENCY_ALERT_MIN = 25.0  # Hz
FREQUENCY_ALERT_MAX = 35.0  # Hz

# ============================================
# PROBABILIDAD DE ANOMALÍAS (PARA SIMULACIÓN)
# ============================================
ANOMALY_PROBABILITY = 0.05  # 5% de probabilidad de generar anomalía
