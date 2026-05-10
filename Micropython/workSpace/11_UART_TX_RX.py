from machine import UART
import time

uart = UART(1, baudrate=9600, tx=17, rx=16)

while True:
    # 🔹 1. TRANSMIT (send data)
    uart.write("Hello Arduino\n")

    # 🔹 2. RECEIVE (check incoming data)
    if uart.any():
        data = uart.read()
        print("Received:", data)

    time.sleep(1)
