from machine import Pin, ADC, PWM
import time

# Potentiometer (ADC input)
pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)   # 0–3.3V range

# LED (PWM output)
led = PWM(Pin(2))
led.freq(1000)

while True:
    # Read analog value (0–4095)
    pot_value = pot.read()

    # Convert ADC (0–4095) → PWM (0–1023)
    duty = int(pot_value / 4095 * 1023)

    # Set LED brightness
    led.duty(duty)

    time.sleep(0.01)
