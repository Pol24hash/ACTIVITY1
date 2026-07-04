from gpiozero import LED, Button, Buzzer
from time import sleep

# Set up GPIO pins for LEDs
green_led = LED(20)
yellow_led = LED(19)
red_led = LED(16)

# Set up GPIO pin for the button
button = Button(21)

# Set up GPIO pin for the buzzer
buzzer = Buzzer(26)

# Initially, the green LED is on
green_led.on()

while True:
    if button.is_pressed:  
        
        green_led.off()
        buzzer.on()
        sleep(0.5)  
        buzzer.off()

       
        yellow_led.on()
        buzzer.on()
        sleep(0.5)  
        buzzer.off()
        sleep(5)
        yellow_led.off()

        
        red_led.on()
        buzzer.on()
        sleep(0.5)  
        buzzer.off()
        sleep(10)
        red_led.off()

        
        green_led.on()
        buzzer.on()
        sleep(0.5)  
        buzzer.off()

    
    if not button.is_pressed:
        green_led.on()

    sleep(0.1)  # Small delay to avoid excessive CPU usage
