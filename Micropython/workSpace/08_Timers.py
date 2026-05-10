from machine import Pin, Timer

led = Pin(2, Pin.OUT)   # Built-in LED (GPIO2)

tim = Timer(0)

def toggle_led(timer):
    led.value(not led.value())   # flip ON ↔ OFF

tim.init(period=1000, mode=Timer.PERIODIC, callback=toggle_led)
