from machine import Pin, PWM
import time

led = PWM(Pin(2))      # LED pin (GPIO2)
led.freq(1000)         # PWM frequency (1 kHz)

while True:
    # Fade in
    for duty in range(0, 1024, 10):
        led.duty(duty)   # 0–1023
        time.sleep(0.01)

    # Fade out
    for duty in range(1023, 0, -10):
        led.duty(duty)
        time.sleep(0.01)
