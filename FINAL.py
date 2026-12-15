
inventory = []
visited_locations = []
stats = {
    "Health": 100,
    "Strength": 10,
    "Agility": 5,
}
current_location = "Start"
game_over = False


def get_choice(prompt, valid_options):
    while True:
        choice = input(prompt).strip()
        if choice in valid_options:
            return choice
        print(f"Invalid choice. Please enter one of: {', '.join(valid_options)}")


# FUNCTION 1: Pick up items without duplicating
def pick_up_item(item_name, location_flag):
    if location_flag not in visited_locations:
        inventory.append(item_name)
        visited_locations.append(location_flag)
        print(f"You picked up: {item_name}")


# FUNCTION 2: Increase player stats
def modify_stat(stat_name, amount, location_flag):
    if location_flag not in visited_locations:
        stats[stat_name] += amount
        visited_locations.append(location_flag)
        print(
            f"{stat_name} increased by {amount}! Current {stat_name}: {stats[stat_name]}"
        )


# FUNCTION 3: Turn-based Combat System
def run_combat(enemy_name, enemy_hp, enemy_damage, location_flag):
    global game_over

    if location_flag in visited_locations:
        print(f"The {enemy_name} is already defeated. The path is clear.")
        return True

    print(f"\n--- COMBAT STARTED: {enemy_name} ---")

    while enemy_hp > 0 and stats["Health"] > 0:
        print(
            f"\nYour HP: {stats['Health']} | {enemy_name} HP: {enemy_hp} | Inventory: {inventory}"
        )
        print("1: Attack")
        print("2: Use Shimmering Toilet Water (+30 HP)")
        print("3: Flee")
        action = get_choice("Choose action (1-3): ", ["1", "2", "3"])

        # Player Action
        if action == "1":
            damage = stats["Strength"]
            if "Iron Crowbar" in inventory:
                damage += 10
            enemy_hp -= damage
            print(f"You strike {enemy_name} for {damage} damage!")

        elif action == "2":
            if "Shimmering Toilet Water" in inventory:
                stats["Health"] += 30
                inventory.remove("Shimmering Toilet Water")
                print("You drink the Shimmering Toilet Water and recover 30 HP!")
            else:
                print("You don't have any Shimmering Toilet Water!")

        elif action == "3":
            if stats["Agility"] >= 10:
                print("Your high agility lets you escape safely!")
                return False
            else:
                print("Not agile enough to escape!")

        # Check if enemy is defeated
        if enemy_hp <= 0:
            print(f"You defeated the {enemy_name}!")
            visited_locations.append(location_flag)
            break

        # Enemy Turn
        stats["Health"] -= enemy_damage
        print(f"{enemy_name} attacks you for {enemy_damage} damage!")

        if stats["Health"] <= 0:
            print("You were defeated...")
            game_over = True
            break

    return True


# LOCATION FUNCTIONS (11 Non-Linear Rooms)


def room1_empty_exhibit():
    print("\n=== 1. The Empty Exhibit ===")
    pick_up_item("Empty Bottle", "loot_bottle")
    choice = get_choice("Where next? (1: Monkey House, 2: Penguin Exhibit): ", ["1", "2"])
    return "MonkeyHouse" if choice == "1" else "PenguinExhibit"


def room2_monkey_house():
    print("\n=== 2. The Monkey House ===")
    pick_up_item("Fresh Meat", "loot_meat")
    modify_stat("Agility", 5, "train_monkey_bars")
    choice = get_choice("Where next? (1: Empty Exhibit, 2: Wolf Den): ", ["1", "2"])
    return "Start" if choice == "1" else "WolfDen"


def room3_penguin_exhibit():
    print("\n=== 3. The Penguin Exhibit ===")
    choice = get_choice(
        "Where next? (1: Restrooms, 2: Wolf Den, 3: Panda Room): ", ["1", "2", "3"]
    )
    if choice == "1":
        return "Restrooms"
    elif choice == "2":
        return "WolfDen"
    return "PandaRoom"


def room4_wolf_den():
    print("\n=== 4. The Wolf Den ===")
    if "WolfPackDefeated" in visited_locations:
        print("The wolves are distracted eating the meat. You slip past.")
        return "BearDen"

    if "Fresh Meat" in inventory:
        print("You toss the Fresh Meat to distract the wolves!")
        inventory.remove("Fresh Meat")
        visited_locations.append("WolfPackDefeated")
        return "BearDen"
    else:
        print("Wolves block the way! You retreat to the Monkey House.")
        return "MonkeyHouse"


def room5_restrooms():
    print("\n=== 5. The Restrooms ===")
    if "Empty Bottle" in inventory:
        inventory.remove("Empty Bottle")
        pick_up_item("Shimmering Toilet Water", "fill_water")
        modify_stat("Health", 20, "drink_faucet")

    choice = get_choice("Where next? (1: Duck Pond, 2: Penguin Exhibit): ", ["1", "2"])
    return "DuckPond" if choice == "1" else "PenguinExhibit"


def room6_duck_pond():
    print("\n=== 6. The Duck Pond ===")
    if "fight_duck" not in visited_locations:
        print("A massive, glowing-eyed duck rises from the reeds and charges!")

    survived = run_combat("Giant Duck", 35, 10, "fight_duck")

    if game_over:
        return "End"
    if not survived:
        return "Restrooms"

    choice = get_choice(
        "Where next? (1: Restrooms, 2: Panda Room, 3: Old Barn): ", ["1", "2", "3"]
    )
    if choice == "1":
        return "Restrooms"
    elif choice == "2":
        return "PandaRoom"
    return "OldBarn"


def room7_panda_room():
    print("\n=== 7. The Panda Room ===")
    modify_stat("Strength", 8, "lift_bamboo")
    choice = get_choice(
        "Where next? (1: Penguin Exhibit, 2: Duck Pond, 3: Reptile House, 4: Old Barn): ",
        ["1", "2", "3", "4"],
    )
    if choice == "1":
        return "PenguinExhibit"
    elif choice == "2":
        return "DuckPond"
    elif choice == "3":
        return "ReptileHouse"
    return "OldBarn"


def room8_reptile_house():
    print("\n=== 8. The Reptile House ===")
    pick_up_item("Iron Crowbar", "loot_crowbar")
    choice = get_choice("Where next? (1: Panda Room, 2: Old Barn): ", ["1", "2"])
    return "PandaRoom" if choice == "1" else "OldBarn"


def room9_old_barn():
    print("\n=== 9. The Old Barn ===")
    print("Moonlight shines through the rafters onto an old workbench.")
    pick_up_item("Zoo Master Key", "loot_key")
    choice = get_choice(
        "Where next? (1: Duck Pond, 2: Panda Room, 3: Bear Den): ", ["1", "2", "3"]
    )
    if choice == "1":
        return "DuckPond"
    elif choice == "2":
        return "PandaRoom"
    return "BearDen"


def room10_bear_den():
    global game_over
    print("\n=== 10. The Bear Den (Final Boss) ===")
    won_boss = run_combat("Giant Grizzly Bear", 80, 18, "fight_bear")

    if game_over:
        return "End"
    if not won_boss:
        return "OldBarn"

    if "Zoo Master Key" in inventory:
        print(
            "\nYou unlock the exit gate behind the Bear Den and escape the zoo! YOU WIN!"
        )
        game_over = True
        return "End"
    else:
        print(
            "The exit gate is locked! You need the Zoo Master Key. You stumble into a dark tunnel..."
        )
        return "LionDen"


def room11_lion_den():
    global game_over
    print("\n=== 11. The Lion Den ===")
    print(
        "You wandered into the Lion Den without a way out! A pride of lions surrounds you. GAME OVER!"
    )
    game_over = True
    return "End"


# MAIN GAME LOOP
def main():
    global current_location

    rooms = {
        "Start": room1_empty_exhibit,
        "MonkeyHouse": room2_monkey_house,
        "PenguinExhibit": room3_penguin_exhibit,
        "WolfDen": room4_wolf_den,
        "Restrooms": room5_restrooms,
        "DuckPond": room6_duck_pond,
        "PandaRoom": room7_panda_room,
        "ReptileHouse": room8_reptile_house,
        "OldBarn": room9_old_barn,
        "BearDen": room10_bear_den,
        "LionDen": room11_lion_den,
    }

    print("Welcome to Midnight at the Zoo!")
    while not game_over and current_location != "End":
        current_location = rooms[current_location]()


if __name__ == "__main__":
    main()