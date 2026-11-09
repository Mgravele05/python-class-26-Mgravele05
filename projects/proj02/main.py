# Starting file for PROJECT 2
# Include your course number, student first and last name, and date in the comment header
# CS 31 Malachi Graveley, 10/08/2026

def display_menu():
  print()
  print("=========================================================")
  print("   WELCOME TO MY ULTRA AWESOME COOL WOW MAD LIBS GAME")
  print("=========================================================")


def play_game(counter):
  counter += 1

  name = input("\nFirstly, what is your name? ")

  print(f"\nHello, {name}! Which story line would you like to explore?")
  print("  a. The Bedroom Night Terrors (FNAF 4)")
  print("  b. Exploring the Safari Zone (Pokemon)\n")

  select_game = input("Which story would you like to select? (a or b): ")
  while select_game.lower() != "a" and select_game.lower() != "b":
    print("Invalid input, try again.")
    select_game = input("Pick a story route (a or b): ")

  if select_game.lower() == "a":
    print("\n--- Route Selected: The Bedroom Night Terrors ---\n")

    verb01 = input("Verb (Past Tense): ")
    body_part = input("Body Part: ")
    adjective = input("Adjective: ")
    animatronic = input(
        "Name an Animatronic (Freddy, Foxy, Chica, Bonnie): "
    )
    color = input("Color: ")
    noun = input("Noun: ")
    number = int(input("Number: "))
    verb02 = input("Action Verb: ")

    print("\n--- Formatting Story... Done! ---\n")

    story_a = f"""I {verb01} quietly up to the left bedroom door, my {body_part} shaking
in absolute fear. The room was freezing and {adjective}, with only the sound 
of the faint breathing echoing down the hall.

I raised and swiftly turned on my flashlight, revealing {animatronic}
towering right in front of me. Its razor-sharp teeth gleaming a dirty {color}, 
and its clawed hand reaching for the {noun} near the door. 
I slammed the door shut and leaned against it, holding it closed for {number} agonizing minutes
until I heard heavy footsteps fading in the distance. I turned back toward the bed, ready to
{verb02} if anything moved."""

    print(story_a)

  elif select_game.lower() == "b":
    print("\n--- Route Selected: Exploring the Safari Zone ---\n")

    adjective = input("Adjective: ")
    pokemon = input("Name of Pokemon: ")
    verb01 = input("Verb (Past Tense): ")
    body = input("Body Part: ")
    color = input("Color: ")
    noun = input("Noun: ")
    number = int(input("Number: "))
    verb02 = input("Action Verb: ")

    print("\n--- Finalizing Story... Done! ---\n")

    story_b = f"""The Safari Zone was surprisingly {adjective} this afternoon. As I walked 
along the muddy path, a giant {pokemon} suddenly {verb01} out of the bushes.

My {body} froze in place. Its skin was bright {color},
and it was messing with a {noun}. I threw {number} rocks in its direction,
distracting it and giving me time to {verb02} out of there before I was noticed."""

    print(story_b)

  print("\n----------------------------------------")
  print(f"Recorded Attempts: You have completed {counter} story attempt(s).")
  print("----------------------------------------")

  return counter


def main():
  display_menu()

  counter = 0

  again = input("\nWould you like to play? (y/n): ")

  while again.lower() != "y" and again.lower() != "n":
    print("Invalid input, try again.")
    again = input("Would you like to play? (y/n): ")

  while again.lower() == "y":

    counter = play_game(counter)

    again = input("\nWould you like to play again? (y/n): ")

    while again.lower() != "y" and again.lower() != "n":
      print("Invalid input, try again.")
      again = input("Would you like to play again? (y/n): ")

  print("\nThank you for playing! See you next time.")


if __name__ == "__main__":
  main()