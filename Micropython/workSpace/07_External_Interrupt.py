from machine import Pin
from time import sleep
print('Welcome')


def handle_interrupt(Pin):
  led.value(1)
  sleep(5)
  led.value(0)
  
  
led = Pin(15, Pin.OUT)
button = Pin(14, Pin.IN)

button.irq(trigger = Pin.IRQ_RISING, handler = handle_interrupt)

while True:

  led.value(1)
  sleep(2)
  led.value(0)
  sleep(1)
