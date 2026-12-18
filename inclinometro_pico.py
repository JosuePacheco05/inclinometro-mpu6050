from machine import Pin, I2C
import time
import math

sda = Pin(0)
scl = Pin(1)
i2c = I2C(0, sda=sda, scl=scl, freq=400000)

PWR_MGMT_1   = 0x6B
CONFIG       = 0x1A
ACCEL_CONFIG = 0x1C
ACCEL_XOUT_H = 0x3B
address      = 0x68

print("Dispositivos I2C:", [hex(d) for d in i2c.scan()])

i2c.writeto_mem(address, PWR_MGMT_1, b'\x00')    # despertar sensor
i2c.writeto_mem(address, CONFIG, b'\x03')        # DLPF = 3 (~44 Hz, respuesta rapida)
i2c.writeto_mem(address, ACCEL_CONFIG, b'\x00')  # rango ±2g

PERIODO = 0.05   # segundos entre lecturas (0.05 = 20 lecturas por segundo)


def leer_eje(registro):
    datos = i2c.readfrom_mem(address, registro, 2)  # alto y bajo juntos
    val = (datos[0] << 8) | datos[1]
    if val > 32767:          # complemento a dos
        val -= 65536
    return val


while True:
    valx = leer_eje(ACCEL_XOUT_H)       # 0x3B
    valy = leer_eje(ACCEL_XOUT_H + 2)   # 0x3D
    valz = leer_eje(ACCEL_XOUT_H + 4)   # 0x3F

    gx = valx / 16384   # a g (rango ±2g)
    gy = valy / 16384
    gz = valz / 16384

    ang_xz = math.degrees(math.atan2(gx, gz)) % 360   # rango 0 a 360
    ang_xy = math.degrees(math.atan2(gx, gy)) % 360
    ang_zy = math.degrees(math.atan2(gz, gy)) % 360

    print("X:{:5.2f}g Y:{:5.2f}g Z:{:5.2f}g | XZ:{:7.1f}° XY:{:7.1f}° ZY:{:7.1f}°".format(
        gx, gy, gz, ang_xz, ang_xy, ang_zy))

    time.sleep(PERIODO)