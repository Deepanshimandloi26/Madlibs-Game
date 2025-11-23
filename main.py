import random

def get_input(word_type):
    return input(f"Enter a {word_type}: ")

# MadLibs story templates
stories = [
    """On a {adjective} day in the {place}, a {adjective2} {noun} was {verb} down the street. It was holding a {adjective3} {noun2} that everyone was curious about. The people of {place2} were {verb2} in surprise. It seemed like nothing could stop the {adjective4} {noun3} from {verb3} towards the {place3}.""",
    
    """One {adjective} afternoon, {name}, a CSE student, went to the {place}. There, they saw a {adjective2} robot that was {verb} around. Suddenly, a {noun} appeared out of nowhere and scared the {adjective3} robot. The {adjective4} {name2} then decided to {verb2} and save the day by coding a solution!""",
    
    """It was a {adjective} {day_of_week} in {month}. {name}, a CSE student, had planned to {verb} at the {place}. However, a {adjective2} {noun} showed up and changed everything. The {noun2} was {verb2} around, making everyone feel {emotion}. {name} decided to {verb3} and solve the mystery of the {adjective3} {noun3} using {technology}."""
]

story = random.choice(stories)

# placeholders in the story
word_types = {
    "adjective": "an adjective",
    "adjective2": "an adjective",
    "adjective3": "an adjective",
    "adjective4": "an adjective",
    "noun": "a noun",
    "noun2": "a noun",
    "noun3": "a noun",
    "place": "a place",
    "place2": "a place",
    "place3": "a place",
    "verb": "a verb",
    "verb2": "a verb",
    "verb3": "a verb",
    "name": "a name",
    "name2": "a name",
    "animal": "an animal",
    "emotion": "an emotion",
    "day_of_week": "a day of the week",
    "month": "a month",
    "technology": "a technology (e.g., AI, JavaScript, Python)"
}

user_inputs = {}
for word_type in word_types:
    user_inputs[word_type] = get_input(word_types[word_type])

filled_story = story.format(**user_inputs)

print("\nHere's your unique Mad Libs story!")
print(filled_story)
