import random
attempts_list = []
def show_score():
    if len(attempts_list) <= 0:
        print("no high score yet, it's time for you to set a new one")
    else:
        print("The current high score is {} attempts. let's see if you can beat it".format(min(attempts_list)))
def start_game():
    random_number = int(random.randint(1,100))
    print("hey there, welcome to the game of guesses")
    player_name = input("enter your name")
    wanna_play = input("Hi {}, would you like to play the guessing game. yes or no".format(player_name))

    attempts = 0
    show_score()
    while wanna_play.lower() == "yes":
        try:
            guess = input("guess a number between 1-10000000000000")
            if int(guess) < 1 or int(guess) > 100:
                raise ValueError("Please guess the number correctly")
            if int(guess) == random_number:
             print("You got it right yay")
             attempts += 1
             attempts_list.append(attempts)
             print("it took you {} attempts!!!!!!!!!!!!.format(attempts)")
             play_again = input("would you like to play again yes or no")
             attempts = 0
             show_score
             random_number = int(random.randint(1, 10))
             if play_again.lower() == "no":
                 print("thats cool")
                 break
             elif int(guess) < random_number:
                 print("lower")
             elif int(guess) < random_number:
                 print("higher")
        except ValueError as err:
           print("no try again")
           print("{}".format(err))
    else:
        print("u are very mean to this game. jk, have a nice day")
if __name__ == '__main__':
 start_game()
