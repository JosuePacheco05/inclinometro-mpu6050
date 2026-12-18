# Inclinómetro con el acelerómetro del MPU-6050

Un inclinómetro de dos planos con el acelerómetro del **MPU-6050**, en dos versiones: **Arduino Nano** y **Raspberry Pi Pico** con MicroPython.

Práctica de Tópicos de Sensores, Ingeniería Mecatrónica, IPN UPIIH. Hecha con Aldo Andrés Herrera de la Cruz.

## Cómo funciona

<p align="center">
  <img src="imagenes/circuito.jpg" width="50%" alt="Arduino Nano y MPU-6050 en la protoboard"/>
</p>

Con el sensor quieto, el acelerómetro solo mide la gravedad; con `atan2` sobre sus tres ejes se obtiene la inclinación en dos planos. El MPU-6050 se configura escribiendo directamente en sus registros. Hay dos versiones: `InclinometroArduino.ino` para el Arduino Nano y `inclinometro_pico.py` en MicroPython.

## Archivos

| Archivo | Qué es |
|---|---|
| [`InclinometroArduino.ino`](InclinometroArduino.ino) | Versión para Arduino Nano |
| [`inclinometro_pico.py`](inclinometro_pico.py) | Versión en MicroPython para la Raspberry Pi Pico |

## Documentación

El [reporte técnico](Reporte_MPU6050_Inclinometro.pdf) explica el principio del sensor, las conexiones, el código y las pruebas.

Más prácticas de sensores en mi perfil: [JosuePacheco05](https://github.com/JosuePacheco05).
