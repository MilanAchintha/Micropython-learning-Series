from machine import Pin, Timer

led = Pin(2, Pin.OUT)
button = Pin(14, Pin.IN, Pin.PULL_DOWN)
tim = Timer(0)

def turn_off(t):
    led.value(0)

def pressed(pin):
    led.value(1)  # turn ON immediately
    tim.init(period=5000, mode=Timer.ONE_SHOT, callback=turn_off)

button.irq(trigger=Pin.IRQ_RISING, handler=pressed)
