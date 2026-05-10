from machine import ADC, Pin
import time

adc = ADC(Pin(34))      # GPIO34 (input only)
adc.atten(ADC.ATTN_11DB)  # range: 0–3.3V

while True:
    value = adc.read()   # 0–4095
    print("ADC Value:", value)
    time.sleep(1)
