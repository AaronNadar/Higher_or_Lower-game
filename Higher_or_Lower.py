import art
import game_data
import random

def celebrity():
    return random.choice(game_data.data)

chosen_person_A = celebrity()
chosen_person_B = celebrity()

while chosen_person_A == chosen_person_B:
    chosen_person_B = celebrity()

is_game_over = False
user_score = 0

while not is_game_over:
    print(art.logo)
    print(f"Compare A: {chosen_person_A['name']}, a {chosen_person_A['description']} from {chosen_person_A['country']}.")
    print(art.vs)
    print(f"Against B: {chosen_person_B['name']}, a {chosen_person_B['description']} from {chosen_person_B['country']}.")

    guessed_answer = input("Who has more followers? Type 'A' or 'B'.") .lower()

    if chosen_person_A['follower_count'] > chosen_person_B['follower_count']:
        correct_option = 'a'
    else:
        correct_option = 'b'

    if guessed_answer == correct_option:
        user_score += 1
        print("\n" * 50)
        print(f"That's Right! Current score: {user_score}")
        chosen_person_A = chosen_person_B
        chosen_person_B = celebrity()
        while chosen_person_A == chosen_person_B:
            chosen_person_B = celebrity()
    else:
        print(f"Sorry, that's wrong. Final score: {user_score}")
        is_game_over = True

