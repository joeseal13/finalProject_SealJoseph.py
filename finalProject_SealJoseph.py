# Joseph Seal
# May 2026
# Final Project - Cyber Salvage: Terminal Escape
# A text-based cyber repair game that uses loops, functions, dictionaries, random events, and time delays.

import random
import time


def slow_print(text, delay=0.02):
    for character in text:
        print(character, end="", flush=True)
        time.sleep(delay)
    print()


def show_status(player):
    print("\n" + "=" * 45)
    print(f"👨‍💻 Technician: {player['name']}")
    print(f"❤️ Health: {player['health']}")
    print(f"⚡ Energy: {player['energy']}")
    print(f"💾 Data Chips: {player['data_chips']}")
    print(f"🧰 Inventory: {', '.join(player['inventory']) if player['inventory'] else 'Empty'}")
    print("=" * 45)


def intro():
    slow_print("\n💻 CYBER SALVAGE: TERMINAL ESCAPE 💻")
    slow_print("You are a PC repair technician called in to fix a crashed underground tech lab.")
    slow_print("The main server has failed, security bots are malfunctioning, and the exits are locked.")
    slow_print("Your mission: collect tools, repair the terminal, and escape before your energy runs out.\n")


def get_choice(options):
    while True:
        choice = input("Choose an option: ").strip()
        if choice in options:
            return choice
        print("Invalid choice. Try again.")


def search_room(player):
    slow_print("\n🔎 You search the room for useful tech supplies...")
    time.sleep(1)

    possible_events = ["tool", "data", "trap", "nothing"]
    event = random.choice(possible_events)

    if event == "tool":
        tools = ["screwdriver", "network cable", "diagnostic scanner", "cooling fan"]
        found_tool = random.choice(tools)

        if found_tool not in player["inventory"]:
            player["inventory"].append(found_tool)
            slow_print(f"✅ You found a {found_tool}!")
        else:
            player["data_chips"] += 1
            slow_print(f"You found another {found_tool}, but you already had one.")
            slow_print("You recycled it for 1 data chip.")

    elif event == "data":
        chips = random.randint(1, 4)
        player["data_chips"] += chips
        slow_print(f"💾 You recovered {chips} data chip(s) from an old workstation.")

    elif event == "trap":
        damage = random.randint(5, 15)
        player["health"] -= damage
        slow_print(f"⚠️ A damaged power panel shocks you for {damage} health!")

    else:
        slow_print("You searched carefully, but found nothing useful.")

    player["energy"] -= random.randint(3, 8)


def repair_station(player):
    slow_print("\n🛠️ You approach a damaged repair station.")

    if "screwdriver" in player["inventory"] and "diagnostic scanner" in player["inventory"]:
        slow_print("You use your screwdriver and diagnostic scanner to repair the station.")
        heal = random.randint(10, 25)
        player["health"] += heal

        if player["health"] > 100:
            player["health"] = 100

        slow_print(f"✅ The repair station activates and restores {heal} health.")
    else:
        slow_print("You need both a screwdriver and a diagnostic scanner to repair this station.")
        slow_print("The failed attempt drains some of your energy.")
        player["energy"] -= 5


def security_encounter(player):
    bot = {
        "name": "Malfunctioning Security Bot",
        "health": random.randint(25, 45),
        "attack": random.randint(6, 14)
    }

    slow_print(f"\n🤖 A {bot['name']} blocks your path!")

    while bot["health"] > 0 and player["health"] > 0:
        print("\n1. Attack with repair tool")
        print("2. Attempt to disable with data chips")
        print("3. Run away")

        choice = get_choice(["1", "2", "3"])

        if choice == "1":
            damage = random.randint(8, 18)
            bot["health"] -= damage
            slow_print(f"🔧 You strike the bot for {damage} damage.")

        elif choice == "2":
            if player["data_chips"] >= 2:
                player["data_chips"] -= 2
                success = random.choice([True, False])

                if success:
                    bot["health"] = 0
                    slow_print("💾 You upload a quick patch and disable the bot!")
                    break
                else:
                    slow_print("The patch failed!")
            else:
                slow_print("You do not have enough data chips to try that.")

        elif choice == "3":
            escape = random.choice([True, False])

            if escape:
                slow_print("🏃 You escaped the bot and found another hallway.")
                player["energy"] -= 8
                return
            else:
                slow_print("The bot blocks your escape!")

        if bot["health"] > 0:
            player["health"] -= bot["attack"]
            slow_print(f"🤖 The bot hits you for {bot['attack']} damage.")

    if player["health"] > 0:
        reward = random.randint(2, 5)
        player["data_chips"] += reward
        slow_print(f"✅ You defeated the bot and salvaged {reward} data chips.")


def final_terminal(player):
    slow_print("\n🖥️ You reach the main terminal.")
    slow_print("To escape, you must repair the terminal and unlock the lab doors.")

    required_tools = ["network cable", "diagnostic scanner", "cooling fan"]
    missing_tools = []

    for tool in required_tools:
        if tool not in player["inventory"]:
            missing_tools.append(tool)

    if len(missing_tools) == 0 and player["data_chips"] >= 3:
        slow_print("You connect the network cable, scan the damaged files, and replace the cooling fan.")
        slow_print("You spend 3 data chips to reboot the security system.")
        player["data_chips"] -= 3
        slow_print("✅ SYSTEM RESTORED.")
        slow_print("🚪 The exit doors unlock. You escape the tech lab!")
        return True
    else:
        slow_print("❌ You are not ready to repair the terminal yet.")

        if missing_tools:
            slow_print("Missing tools: " + ", ".join(missing_tools))

        if player["data_chips"] < 3:
            slow_print("You also need at least 3 data chips.")

        player["energy"] -= 10
        return False


def main_menu():
    print("\nWhat would you like to do?")
    print("1. Search the room")
    print("2. Repair station")
    print("3. Check status")
    print("4. Move forward")
    print("5. Attempt final terminal repair")


def main():
    intro()

    player_name = input("Enter your technician name: ").strip()

    if player_name == "":
        player_name = "Tech"

    player = {
        "name": player_name,
        "health": 100,
        "energy": 80,
        "data_chips": 0,
        "inventory": []
    }

    game_won = False

    while player["health"] > 0 and player["energy"] > 0 and not game_won:
        main_menu()
        choice = get_choice(["1", "2", "3", "4", "5"])

        if choice == "1":
            search_room(player)

        elif choice == "2":
            repair_station(player)

        elif choice == "3":
            show_status(player)

        elif choice == "4":
            slow_print("\n🚶 You move deeper into the lab...")
            player["energy"] -= random.randint(4, 9)

            encounter_chance = random.randint(1, 100)

            if encounter_chance <= 60:
                security_encounter(player)
            else:
                slow_print("The hallway is quiet. You move safely.")

        elif choice == "5":
            game_won = final_terminal(player)

    if game_won:
        slow_print("\n🎉 YOU WIN! You repaired the system and escaped.")
    else:
        slow_print("\n💀 GAME OVER.")

        if player["health"] <= 0:
            slow_print("Your health reached zero.")

        if player["energy"] <= 0:
            slow_print("Your energy ran out before you could escape.")

    slow_print("\nThanks for playing Cyber Salvage: Terminal Escape!")


if __name__ == "__main__":
    main()
