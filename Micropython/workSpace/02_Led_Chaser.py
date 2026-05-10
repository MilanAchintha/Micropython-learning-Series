from machine import Pin
from time import sleep

led_one = Pin(21, Pin.OUT)
led_two= Pin(22, Pin.OUT)
led_three = Pin(23, Pin.OUT)

led_one.value(1)
led_two.value(1)
led_three.value(1)
sleep(1)
led_one.value(0)
led_two.value(0)
led_three.value(0)
sleep(0.25)
while True:
  led_one.value(1)
  led_two.value(0)
  led_three.value(0)
  sleep(0.5)
  
  led_one.value(0)
  led_two.value(1)
  led_three.value(0)
  sleep(0.5)
  
  led_one.value(0)
  led_two.value(0)
  led_three.value(1)
  sleep(0.5)

