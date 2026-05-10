from machine import Pin
import network
import socket

# WiFi credentials
ssid = "YOUR_WIFI"
password = "YOUR_PASSWORD"

# LED
led = Pin(2, Pin.OUT)

# Connect to WiFi
sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.connect(ssid, password)

while not sta.isconnected():
    pass

print("Connected:", sta.ifconfig())

# Create socket server
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
s = socket.socket()
s.bind(addr)
s.listen(1)

print("Server running...")

while True:
    cl, addr = s.accept()
    print('Client connected from', addr)

    request = cl.recv(1024)

    # Control LED
    if b'/on' in request:
        led.value(1)
    if b'/off' in request:
        led.value(0)

    # HTML page
    response = """HTTP/1.1 200 OK

    <html>
    <body>
    <h1>ESP32 Web Server</h1>
    <p><a href="/on">Turn ON</a></p>
    <p><a href="/off">Turn OFF</a></p>
    </body>
    </html>
    """

    cl.send(response)
    cl.close()
