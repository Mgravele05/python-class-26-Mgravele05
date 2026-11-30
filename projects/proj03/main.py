# CS 31 Malachi Graveley, 11/29/2026
# Project 3
import random


def show_card(name, pokemon_type, hp, attack, defense, speed, special):
    print("\n ______________________")
    print(f"  {name:<13}HP {hp:>3}")
    print(f"  {pokemon_type} type")
    print(" ______________________")
    print(f"  Attack    {attack:>10}")
    print(f"  Defense   {defense:>10}")
    print(f"  Speed     {speed:>10}")
    print(f"  Special   {special:>10}")
    print(" ______________________")


def main():
    generate = input("Would you like to generate a character? (yes/no): ").lower()

    # Ask again until the answer is yes or no
    while generate != "yes" and generate != "no":
        generate = input("Please type yes or no: ").lower()

    while generate == "yes":
        name = input("Name your Pokemon: ")
        if name == "":
            name = "Lucario"
            print(f"Default name selected: {name}")

        # This picks a random type and stats for the Pokemon
        num = random.randint(1, 3)

        if num == 1:
            pokemon_type = "Fire"
        elif num == 2:
            pokemon_type = "Water"
        elif num == 3:
            pokemon_type = "Grass"

        hp = random.randint(50, 100)
        attack = random.randint(5, 20)
        defense = random.randint(5, 20)
        speed = random.randint(5, 20)
        special = random.randint(5, 20)

        show_card(name, pokemon_type, hp, attack, defense, speed, special)

        # Picks a random wild Pokemon
        pokemon = ["Tepig", "Oshawott", "Snivy"]
        choice = random.choice(pokemon)
        print(f"\nA wild {choice} has appeared!")

        if choice == pokemon[0]:
            wild_pokemon_type = "Fire"
        elif choice == pokemon[1]:
            wild_pokemon_type = "Water"
        elif choice == pokemon[2]:
            wild_pokemon_type = "Grass"

        wild_hp = random.randint(50, 100)
        wild_attack = random.randint(5, 20)
        wild_defense = random.randint(5, 20)
        wild_speed = random.randint(5, 20)
        wild_special = random.randint(5, 20)

        show_card(choice, wild_pokemon_type, wild_hp, wild_attack,
                  wild_defense, wild_speed, wild_special)

        # Save the starting HP
        max_hp = hp
        max_wild_hp = wild_hp

        battle_again = "yes"

        # Repeat the battle
        while battle_again == "yes":
            hp = max_hp
            wild_hp = max_wild_hp

            print("\nBATTLE!")

            # Battle until one Pokemon runs out of HP
            while hp > 0 and wild_hp > 0:
                damage = random.randint(1, attack)
                wild_hp -= damage
                print(f"{name} hits {damage} ({choice} HP: {wild_hp})", end="")

                if wild_hp > 0:
                    wild_damage = random.randint(1, wild_attack)
                    hp -= wild_damage
                    print(f" | {choice} hits {wild_damage} ({name} HP: {hp})",
                          end="")

                # This gives a chance to heal
                if hp > 0 and random.randint(1, 5) == 1:
                    heal = random.randint(5, 10)
                    hp += heal
                    print(f" | {name} heals {heal} ({name} HP: {hp})", end="")

                print()

            # This says the winner
            if hp > 0:
                print(f"\n{name} wins!")
            else:
                print(f"\n{choice} wins!")

            battle_again = input("\nBattle again? (yes/no): ").lower()

            while battle_again != "yes" and battle_again != "no":
                battle_again = input("Please type yes or no: ").lower()

        generate = input("Would you like to generate a character? (yes/no): ").lower()

        while generate != "yes" and generate != "no":
            generate = input("Please type yes or no: ").lower()

    print("Thanks for playing!")


if __name__ == "__main__":
    main()