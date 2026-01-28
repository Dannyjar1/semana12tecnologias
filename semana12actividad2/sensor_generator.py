"""
Sistema de Monitoreo de Vibraciones Industriales con Edge Computing
====================================================================

Este script simula un sensor IoT con procesamiento inteligente en el borde (edge computing).
Implementa:
- Generación realista de datos de sensores
- Estructura de datos profesional con metadatos completos
- Filtrado inteligente para reducir transmisiones innecesarias
- Detección de anomalías y alertas automáticas
- Estadísticas de optimización de ancho de banda

Autor: Proyecto IoT - UIDE
Fecha: Enero 2026
"""

import json
import time
import random
from datetime import datetime
from typing import Dict, Optional, Tuple
import config

# ============================================
# CLASE PRINCIPAL DEL SENSOR
# ============================================

class SensorVibracionIndustrial:
    """
    Simula un sensor de vibración industrial con capacidades de edge computing.
    """
    
    def __init__(self):
        """Inicializa el sensor con estado inicial"""
        self.lectura_anterior: Optional[Dict] = None
        self.total_lecturas_generadas = 0
        self.total_lecturas_transmitidas = 0
        self.total_lecturas_descartadas = 0
        self.alertas_generadas = 0
        
        print("=" * 70)
        print("SISTEMA DE MONITOREO DE VIBRACIONES INDUSTRIALES".center(70))
        print("Edge Computing Habilitado".center(70))
        print("=" * 70)
        print(f"\n📍 Dispositivo: {config.DEVICE_ID}")
        print(f"📍 Tipo: {config.SENSOR_TYPE}")
        print(f"📍 Ubicación: {config.LOCATION['planta']} - {config.LOCATION['sector']}")
        print(f"📍 Equipo: {config.LOCATION['equipo']}")
        print(f"\n⏱️  Intervalo de muestreo: {config.SAMPLING_INTERVAL_SECONDS} segundos")
        print(f"🔧 Umbrales de filtrado - Vibración: ±{config.VIBRATION_DELTA_THRESHOLD} mm/s")
        print(f"🔧 Umbrales de filtrado - Frecuencia: ±{config.FREQUENCY_DELTA_THRESHOLD} Hz")
        print(f"🔧 Umbrales de filtrado - Temperatura: ±{config.TEMPERATURE_DELTA_THRESHOLD} °C")
        print("\n" + "=" * 70)
        print("Iniciando monitoreo...\n")
    
    def generar_lectura_sensor(self) -> Tuple[float, float, float, bool]:
        """
        Genera valores realistas de los sensores con posibilidad de anomalías.
        
        Returns:
            Tupla con (vibración, frecuencia, temperatura, es_anomalía)
        """
        es_anomalia = random.random() < config.ANOMALY_PROBABILITY
        
        if es_anomalia:
            # Generar anomalía: vibración excesiva
            vibracion = random.uniform(
                config.VIBRATION_ALERT_THRESHOLD,
                config.VIBRATION_ALERT_THRESHOLD + 3.0
            )
            # La frecuencia y temperatura también pueden estar alteradas
            frecuencia = random.uniform(
                config.FREQUENCY_NORMAL_MEAN - 5,
                config.FREQUENCY_NORMAL_MEAN + 5
            )
            temperatura = random.uniform(
                config.TEMPERATURE_NORMAL_MAX,
                config.TEMPERATURE_ALERT_THRESHOLD + 5
            )
        else:
            # Generación normal con distribución gaussiana
            vibracion = random.gauss(
                config.VIBRATION_NORMAL_MEAN,
                config.VIBRATION_NOISE_STDDEV
            )
            vibracion = max(config.VIBRATION_NORMAL_MIN, 
                          min(config.VIBRATION_NORMAL_MAX, vibracion))
            
            frecuencia = random.gauss(
                config.FREQUENCY_NORMAL_MEAN,
                config.FREQUENCY_NOISE_STDDEV
            )
            frecuencia = max(config.FREQUENCY_NORMAL_MIN,
                           min(config.FREQUENCY_NORMAL_MAX, frecuencia))
            
            temperatura = random.gauss(
                config.TEMPERATURE_NORMAL_MEAN,
                config.TEMPERATURE_NOISE_STDDEV
            )
            temperatura = max(config.TEMPERATURE_NORMAL_MIN,
                            min(config.TEMPERATURE_NORMAL_MAX, temperatura))
        
        return (
            round(vibracion, 2),
            round(frecuencia, 2),
            round(temperatura, 2),
            es_anomalia
        )
    
    def evaluar_condiciones_alerta(self, vibracion: float, frecuencia: float, 
                                   temperatura: float) -> Tuple[str, str]:
        """
        Evalúa las condiciones de alerta basándose en los umbrales configurados.
        
        Returns:
            Tupla con (nivel_alerta, descripción)
        """
        alertas = []
        
        if vibracion >= config.VIBRATION_ALERT_THRESHOLD:
            alertas.append(f"⚠️ VIBRACIÓN CRÍTICA: {vibracion} mm/s")
        
        if temperatura >= config.TEMPERATURE_ALERT_THRESHOLD:
            alertas.append(f"🔥 TEMPERATURA ALTA: {temperatura} °C")
        
        if frecuencia < config.FREQUENCY_ALERT_MIN or frecuencia > config.FREQUENCY_ALERT_MAX:
            alertas.append(f"⚡ FRECUENCIA FUERA DE RANGO: {frecuencia} Hz")
        
        if alertas:
            return "CRITICO", " | ".join(alertas)
        elif (vibracion > config.VIBRATION_NORMAL_MAX * 0.9 or 
              temperatura > config.TEMPERATURE_NORMAL_MAX * 0.9):
            return "PRECAUCION", "Valores aproximándose a límites"
        else:
            return "NORMAL", "Operación dentro de parámetros normales"
    
    def debe_transmitir_lectura(self, vibracion: float, frecuencia: float,
                               temperatura: float, nivel_alerta: str) -> Tuple[bool, str]:
        """
        Lógica de Edge Computing: decide si la lectura debe transmitirse.
        
        Esta es la LÓGICA CLAVE del procesamiento en el borde.
        
        Returns:
            Tupla con (debe_transmitir, razón)
        """
        # REGLA 1: Siempre transmitir la primera lectura
        if self.lectura_anterior is None:
            return True, "Primera lectura (inicialización)"
        
        # REGLA 2: Siempre transmitir si hay alerta crítica o precaución
        if nivel_alerta in ["CRITICO", "PRECAUCION"]:
            return True, f"Alerta detectada: {nivel_alerta}"
        
        # REGLA 3: Filtrado por delta (ahorro de ancho de banda)
        # Solo transmitir si hay cambio significativo
        lect_ant = self.lectura_anterior["readings"]
        
        delta_vibracion = abs(vibracion - lect_ant["vibracion"]["valor"])
        delta_frecuencia = abs(frecuencia - lect_ant["frecuencia"]["valor"])
        delta_temperatura = abs(temperatura - lect_ant["temperatura"]["valor"])
        
        cambio_significativo = (
            delta_vibracion >= config.VIBRATION_DELTA_THRESHOLD or
            delta_frecuencia >= config.FREQUENCY_DELTA_THRESHOLD or
            delta_temperatura >= config.TEMPERATURE_DELTA_THRESHOLD
        )
        
        if cambio_significativo:
            return True, (f"Cambio significativo detectado "
                         f"(ΔV={delta_vibracion:.2f}, "
                         f"ΔF={delta_frecuencia:.2f}, "
                         f"ΔT={delta_temperatura:.2f})")
        
        # REGLA 4: Descartar si no hay cambio significativo
        return False, (f"Sin cambios significativos "
                      f"(ΔV={delta_vibracion:.2f} < {config.VIBRATION_DELTA_THRESHOLD}, "
                      f"ΔF={delta_frecuencia:.2f} < {config.FREQUENCY_DELTA_THRESHOLD}, "
                      f"ΔT={delta_temperatura:.2f} < {config.TEMPERATURE_DELTA_THRESHOLD})")
    
    def construir_payload_json(self, vibracion: float, frecuencia: float,
                               temperatura: float, nivel_alerta: str,
                               descripcion_alerta: str) -> Dict:
        """
        Construye el payload JSON con estructura profesional.
        
        Este es el MODELO DE INFORMACIÓN profesional con metadatos completos.
        """
        timestamp_unix = int(time.time())
        timestamp_iso = datetime.utcnow().isoformat() + "Z"
        
        payload = {
            # Identificación del dispositivo
            "device_id": config.DEVICE_ID,
            "sensor_type": config.SENSOR_TYPE,
            
            # Marca temporal (crítico para series temporales)
            "timestamp": timestamp_unix,
            "timestamp_iso": timestamp_iso,
            
            # Ubicación geográfica y lógica
            "location": config.LOCATION,
            
            # Lecturas del sensor con unidades explícitas
            "readings": {
                "vibracion": {
                    "valor": vibracion,
                    "unidad": "mm/s RMS",
                    "rango_normal": f"{config.VIBRATION_NORMAL_MIN}-{config.VIBRATION_NORMAL_MAX}"
                },
                "frecuencia": {
                    "valor": frecuencia,
                    "unidad": "Hz",
                    "rango_normal": f"{config.FREQUENCY_NORMAL_MIN}-{config.FREQUENCY_NORMAL_MAX}"
                },
                "temperatura": {
                    "valor": temperatura,
                    "unidad": "°C",
                    "rango_normal": f"{config.TEMPERATURE_NORMAL_MIN}-{config.TEMPERATURE_NORMAL_MAX}"
                }
            },
            
            # Estado y alertas
            "status": {
                "nivel_alerta": nivel_alerta,
                "descripcion": descripcion_alerta,
                "salud_dispositivo": "OPERATIVO"
            },
            
            # Metadatos de procesamiento
            "metadata": {
                "version_firmware": "1.0.0",
                "procesamiento_edge": True,
                "lectura_numero": self.total_lecturas_generadas
            }
        }
        
        return payload
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de optimización de ancho de banda"""
        if self.total_lecturas_generadas > 0:
            tasa_transmision = (self.total_lecturas_transmitidas / 
                               self.total_lecturas_generadas) * 100
            tasa_descarte = (self.total_lecturas_descartadas / 
                            self.total_lecturas_generadas) * 100
            ahorro_ancho_banda = 100 - tasa_transmision
            
            print("\n" + "=" * 70)
            print("ESTADÍSTICAS DE EDGE COMPUTING".center(70))
            print("=" * 70)
            print(f"📊 Total de lecturas generadas: {self.total_lecturas_generadas}")
            print(f"📤 Lecturas transmitidas: {self.total_lecturas_transmitidas} ({tasa_transmision:.1f}%)")
            print(f"🚫 Lecturas descartadas: {self.total_lecturas_descartadas} ({tasa_descarte:.1f}%)")
            print(f"⚠️  Alertas generadas: {self.alertas_generadas}")
            print(f"💾 Ahorro de ancho de banda: {ahorro_ancho_banda:.1f}%")
            print("=" * 70 + "\n")
    
    def ejecutar_ciclo_lectura(self):
        """Ejecuta un ciclo completo de lectura y procesamiento"""
        # 1. GENERACIÓN: Obtener lecturas del sensor
        vibracion, frecuencia, temperatura, es_anomalia = self.generar_lectura_sensor()
        self.total_lecturas_generadas += 1
        
        # 2. EVALUACIÓN: Analizar condiciones de alerta
        nivel_alerta, descripcion_alerta = self.evaluar_condiciones_alerta(
            vibracion, frecuencia, temperatura
        )
        
        # 3. TRATAMIENTO (EDGE COMPUTING): Decidir si transmitir
        debe_transmitir, razon = self.debe_transmitir_lectura(
            vibracion, frecuencia, temperatura, nivel_alerta
        )
        
        # 4. EMPAQUETADO: Construir payload JSON
        payload = self.construir_payload_json(
            vibracion, frecuencia, temperatura, nivel_alerta, descripcion_alerta
        )
        
        # 5. ACCIÓN: Transmitir o descartar
        if debe_transmitir:
            # Simular transmisión (en producción: MQTT, HTTP, LoRaWAN, etc.)
            self.transmitir_datos(payload, razon, es_anomalia)
            self.lectura_anterior = payload
            self.total_lecturas_transmitidas += 1
            
            if nivel_alerta in ["CRITICO", "PRECAUCION"]:
                self.alertas_generadas += 1
        else:
            # Descartar datos por filtrado edge
            self.descartar_datos(payload, razon)
            self.total_lecturas_descartadas += 1
    
    def transmitir_datos(self, payload: Dict, razon: str, es_anomalia: bool):
        """Simula la transmisión de datos a la nube/gateway"""
        # Serializar a JSON (simula preparación para red)
        json_string = json.dumps(payload, indent=2, ensure_ascii=False)
        tamanio_bytes = len(json_string.encode('utf-8'))
        
        print(f"\n{'🔴 ANOMALÍA DETECTADA' if es_anomalia else '📤 TRANSMITIENDO DATOS'}")
        print(f"├─ Timestamp: {payload['timestamp_iso']}")
        print(f"├─ Vibración: {payload['readings']['vibracion']['valor']} mm/s")
        print(f"├─ Frecuencia: {payload['readings']['frecuencia']['valor']} Hz")
        print(f"├─ Temperatura: {payload['readings']['temperatura']['valor']} °C")
        print(f"├─ Nivel Alerta: {payload['status']['nivel_alerta']}")
        print(f"├─ Razón transmisión: {razon}")
        print(f"└─ Tamaño payload: {tamanio_bytes} bytes")
        
        if payload['status']['nivel_alerta'] == "CRITICO":
            print(f"   ⚠️  {payload['status']['descripcion']}")
    
    def descartar_datos(self, payload: Dict, razon: str):
        """Registra datos descartados (solo log local, no transmite)"""
        print(f"\n🔕 DATOS DESCARTADOS (Edge Filtering)")
        print(f"├─ Timestamp: {payload['timestamp_iso']}")
        print(f"├─ Vibración: {payload['readings']['vibracion']['valor']} mm/s")
        print(f"└─ Razón: {razon}")
    
    def ejecutar(self):
        """Bucle principal de ejecución del sensor"""
        try:
            contador = 0
            while True:
                self.ejecutar_ciclo_lectura()
                
                # Mostrar estadísticas cada 10 lecturas
                contador += 1
                if contador % 10 == 0:
                    self.mostrar_estadisticas()
                
                # Esperar intervalo de muestreo
                time.sleep(config.SAMPLING_INTERVAL_SECONDS)
                
        except KeyboardInterrupt:
            print("\n\n⏹️  Deteniendo sensor...")
            self.mostrar_estadisticas()
            print("✅ Sensor detenido correctamente\n")


# ============================================
# PUNTO DE ENTRADA PRINCIPAL
# ============================================

if __name__ == "__main__":
    sensor = SensorVibracionIndustrial()
    sensor.ejecutar()
