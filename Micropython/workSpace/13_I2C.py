from machine import Pin, I2C
import time

# 1. Initialize I2C (ESP32 default pins)
i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)

# 2. Scan I2C devices
devices = i2c.scan()
print("I2C devices found:", devices)

# TMP116 I2C address (common is 0x48)
addr = 0x48

# 3. Main loop
while True:
    try:
        # Read 2 bytes from temperature register (0x00)
        data = i2c.readfrom_mem(addr, 0x00, 2)

        # Convert bytes to raw value
        raw = (data[0] << 8) | data[1]

        # Convert to temperature (TMP116 resolution)
        temp = raw * 0.0078125

        print("Temperature:", temp, "°C")

    except Exception as e:
        print("Error:", e)

    time.sleep(1)
