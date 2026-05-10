from machine import Pin
from time import sleep

led = Pin(2, Pin.OUT)

while True:
  
  led.value(1) # led ON
  print("LED ON")
  sleep(0.5)
  led.value(0) # led OFF
  print("LED OFF3")
  sleep(0.5)

