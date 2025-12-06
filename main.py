from art import logo, vs
from game_data import data
import random
final_score = 0
repeat = True

def a_greater_than_b(dictionary1, dictionary2):
    return dictionary1["follower_count"] >= dictionary2["follower_count"]

def evaluate_guess(a_gt_b, answer):
    if answer == "a" and a_gt_b:
        return True
    elif answer == "b" and not a_gt_b:
        return True
    else:
        return False

def show_result(guessed_rt, score):
    print("\n" * 20)
    print(logo)
    if guessed_rt:
        print(f"You're right! Current score: {score}")
    else:
        print(f"Sorry, that's wrong. Final score: {score}")

def compare_prompt(dictionary1, dictionary2):
    print(
        f"Compare A: {dictionary1["name"]}, {dictionary1["description"]} from {dictionary1["country"]}.\n")
    print(vs)
    print(
        f"Against B: {dictionary2["name"]}, {dictionary2["description"]} from {dictionary2["country"]}.")
    answer = input("Who has more followers? Type 'A' or 'B': ").lower()
    while answer != "a" and answer != "b":
        answer = input("Invalid input. Who has more followers? Type 'A' or 'B': ").lower()
    return answer

data_index = random.sample(list(range(0,len(data))), 2)
print(logo)

while repeat:
    print(f"{data_index[0]}, {data[data_index[0]]}") ###
    print(f"{data_index[1]}, {data[data_index[1]]}") ###
    user_choice = compare_prompt(data[data_index[0]], data[data_index[1]])
    guess_is_right = evaluate_guess(a_greater_than_b(data[data_index[0]], data[data_index[1]]), user_choice)
    if guess_is_right:
        final_score += 1
        repeat = True
        show_result(guess_is_right, final_score)
        data_index[0] = data_index[1]
        while data_index[0] == data_index[1]:
            data_index[1] = random.randrange(len(data))
    else:
        repeat = False
        show_result(guess_is_right, final_score)
