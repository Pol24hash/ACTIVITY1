from gpiozero import Buzzer, Button
from time import sleep

# Set up the buzzer and button
buzzer = Buzzer(26)  # Replace with the correct pin number
button = Button(20)  # Replace with the correct pin number

# Define the duration for how long the buzzer will stay on after button press
buzz_duration = 2  # in seconds

while True:
    if button.is_pressed:
        print("Button pressed! Buzzer on.")
        buzzer.on()  # Turn the buzzer on
        sleep(buzz_duration)  # Keep the buzzer on for the specified time
        buzzer.off()  # Turn the buzzer off
        print("Buzzer off.")
    else:
        sleep(0.1)  # Wait for a short time before checking again
