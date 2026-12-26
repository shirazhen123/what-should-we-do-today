import random

# Constants
WELCOME_MESSAGE = "Welcome to What Should We Do Today!"
PARTICIPANTS_PROMPT = "Please enter the number of participants: "
POSITIVE_INTEGER_ERROR = "Invalid input. Please enter a positive integer."
EMPTY_INPUT_ERROR = "Input cannot be empty. Please try again."
DUPLICATE_NAME_ERROR = ("This name is already taken. Please choose another "
                        "name.")
NAME_PROMPT = "Enter your name: "
SUGGESTION_PROMPT = "Enter your suggestion: "
GOODBYE_MESSAGE = "Thank you and see you next week!"


def get_positive_integer():
    """Gets a positive integer from the user."""
    while True:
        try:
            number = int(input(PARTICIPANTS_PROMPT))
            if number > 0:
                return number
            print(POSITIVE_INTEGER_ERROR)
        except ValueError:
            print(POSITIVE_INTEGER_ERROR)


def get_non_empty_input(prompt):
    """Gets a non-empty string from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(EMPTY_INPUT_ERROR)


def get_unique_name(proposals):
    """Gets a name that has not been used by another participant."""
    while True:
        name = get_non_empty_input(NAME_PROMPT)

        if any(existing_name.casefold() == name.casefold()
               for existing_name, _ in proposals):
            print(DUPLICATE_NAME_ERROR)
        else:
            return name


def announce_winner(winner_name, winner_suggestion):
    """Announces the randomly selected suggestion."""
    print("\n" + "=" * 35)
    print("And the winner is...")
    print(f"{winner_suggestion}, suggested by {winner_name}!")
    print("=" * 35)


def main():
    print(WELCOME_MESSAGE + "\n")

    participants = get_positive_integer()
    proposals = []

    for i in range(participants):
        print(f"\nParticipant {i + 1}:")
        name = get_unique_name(proposals)
        suggestion = get_non_empty_input(SUGGESTION_PROMPT)
        proposals.append((name, suggestion))

    winner_name, winner_suggestion = random.choice(proposals)

    announce_winner(winner_name, winner_suggestion)


if __name__ == "__main__":

    main()
