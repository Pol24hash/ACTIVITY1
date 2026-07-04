from gpiozero import LED
from gpiozero import Button

button = Button(21)
led = LED(20)

# Initially, the LED should be ON since the button is not pressed
led.on()

while True:
    if button.is_pressed:
        led.off()  # Turn the LED off when the button is pressed
    else:
        led.on()   # Turn the LED on when the button is not pressed
