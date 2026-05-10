from machine import Pin, SPI
import time

spi = SPI(1, baudrate=1000000, polarity=0, phase=0,
          sck=Pin(18), mosi=Pin(23), miso=Pin(19))

cs = Pin(5, Pin.OUT)

while True:
    cs.value(0)  # select device
    spi.write(b'Hello SPI')
    cs.value(1)  # deselect device

    time.sleep(1)
