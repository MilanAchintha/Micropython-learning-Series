from machine import Pin
from time import sleep

print('Welcome in void loop Robotech & Automation')

led = Pin(23, Pin.OUT)    # 22 number in is Output
button = Pin(22, Pin.IN)  # 23 number pin is input

while True:
  
  button_state = button.value()
  if button_state == True:     # if pressed the button
      led.value(1)             # led will turn ON
  else:                       # if button not pressed
      led.value(0)             # led will turn OFF


