from gpiozero import Button, LED
from random import randint
from time import sleep, time  


player1_button = Button(20)
player2_button = Button(26)
game_led = LED(21)


player1_score = 0
player2_score = 0


def start_round():
    global player1_score, player2_score

    
    wait_time = randint(1, 5)

   
    game_led.off()

    
    sleep(wait_time)

    
    game_led.on()

   
    round_start_time = time()  

   
    while True:
        if player1_button.is_pressed:
            # Player 1 presses first
            player1_score += 1
            print(f"Player 1 wins this round! Score: Player 1 - {player1_score}, Player 2 - {player2_score}")
            game_led.off()
            break
        elif player2_button.is_pressed:
            # Player 2 presses first
            player2_score += 1
            print(f"Player 2 wins this round! Score: Player 1 - {player1_score}, Player 2 - {player2_score}")
            game_led.off()
            break

# Main game loop
while True:
    start_round()
    sleep(1)  # A short pause before the next round
