# Inclinómetro con el acelerómetro del MPU-6050

Con el sensor quieto, el acelerómetro del MPU-6050 solo mide la gravedad; con `atan2` entre sus ejes sale la inclinación en dos planos. Hay dos versiones: Arduino Nano y Raspberry Pi Pico con MicroPython. Las dos configuran el sensor escribiendo directo en sus registros, sin bibliotecas.

Práctica de Tópicos de Sensores, Ingeniería Mecatrónica, IPN UPIIH. Hecha con Aldo Andrés Herrera de la Cruz.

<p align="center">
  <img src="imagenes/circuito.jpg" width="50%" alt="Arduino Nano y MPU-6050 en la protoboard"/>
</p>

## Requisitos

- Módulo MPU-6050 (I2C, dirección `0x68`)
- **Versión Arduino:** Arduino Nano y Arduino IDE
- **Versión Pico:** Raspberry Pi Pico con MicroPython y [Thonny](https://thonny.org)

## Conexiones

| MPU-6050 | Arduino Nano | Raspberry Pi Pico |
|---|---|---|
| VCC | 5 V | 3V3(OUT), pin 36 |
| GND | GND | GND |
| SDA | A4 | GP0, pin 1 |
| SCL | A5 | GP1, pin 2 |

## Cómo correrlo

**Arduino Nano**

1. Sube `InclinometroArduino.ino`.
2. Abre el monitor serie a **9600 baudios**. Cada 50 ms imprime las lecturas crudas del acelerómetro y los ángulos XZ y YZ (0 a 360°):
   ```
   Acelerometro x,y,z: 120,-340,16210     Ángulos XZ,YZ :0,358
   ```

**Raspberry Pi Pico**

1. Abre `inclinometro_pico.py` en Thonny y córrelo con F5 (o guárdalo en la Pico como `main.py` para que arranque solo).
2. Primero imprime los dispositivos del bus I2C (debe salir `0x68`) y luego, 20 veces por segundo, la aceleración en g y tres ángulos:
   ```
   X: 0.01g Y:-0.02g Z: 0.99g | XZ:    0.6° XY:  153.4° ZY:   91.2°
   ```

## Configuración

| Dónde | Qué | Valor |
|---|---|---|
| Pico | `PERIODO` | Segundos entre lecturas (0.05 = 20 por segundo) |
| Pico | `CONFIG` | Filtro digital del sensor, DLPF = 3 (~44 Hz) |
| Ambas | `ACCEL_CONFIG` | Rango ±2 g (16384 cuentas por g) |
| Arduino | `MPU6050_CONFIG` | Filtro digital, valor `0x06` |

## Si algo no funciona

- **En la Pico la lista de dispositivos sale vacía:** revisa SDA en GP0 y SCL en GP1, y que el sensor tenga 3.3 V.
- **Los ángulos brincan al mover el sensor:** es normal; el acelerómetro solo da la inclinación correcta cuando el sensor está quieto, porque al moverlo también mide esa aceleración.

## Estructura

```
InclinometroArduino.ino           versión para Arduino Nano
inclinometro_pico.py              versión en MicroPython para la Pico
imagenes/                         foto del circuito
Reporte_MPU6050_Inclinometro.pdf
```

## Documentación

El [reporte técnico](Reporte_MPU6050_Inclinometro.pdf) explica el principio del acelerómetro, las conexiones, el código y las pruebas.
