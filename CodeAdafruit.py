import board
import digitalio
import time

led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT
while True:
    print("panko a. cat")
    led.value = True
    time.sleep(0.4)
    led.value = False
    time.sleep(0.5)
