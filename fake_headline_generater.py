#import the random module
import random

subjects = [
    "Shahrukh khan",
    "Virat kohli",
    "Nirmala Sitaraman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickhaw Driver from Delhi",
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates",
]

places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    "inside parliament",
    "at Ganga Ghat",
    "during IPL Match",
    "at India Gate",
]

# start  the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want to generate another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        print("\nThanks for using the Fake News Headline Generator. Have a fun day")
        break

