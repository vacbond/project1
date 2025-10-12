import random

print(f"Welcome to the Random Loadout Generator!\n"
      f"This tool will help you create a random loadout for your game character.\n"
      f"You can choose from three builds: Light, Medium, and Heavy.\n"
      f"Each build has its own set of weapons, specializations, and gadgets.\n"
      f"You can either get a completely random loadout or specify your build.\n")

builds = ["Light", "Medium", "Heavy"]

loadouts = {
    "Light": {
        "weapons": ["93R", "ARN-220", "DAGGER", "LH1", "M11", "M26 MATTER", "RECURVE BOW", "SH1900", "SR-84", "SWORD", "THROWING KNIVES", "V9S", "XP54"],
        "specializations": ["GRAPPLING HOOK", "CLOAKING DEVICE", "EVASIVE DASH"],
        "gadgets": ["BREACH CHARGE", "GATEWAY", "GLITCH GRENADE", "GRAVITY VORTEX", "H+ INFUSER", "SONAR GRENADE", "NULLIFIER", "THERMAL BORE", "THERMAL VISION", "TRACKING DART", "VANISHING BOMB"]
    },
    "Medium": {
        "weapons": ["CB-01 REPEATER", "AKM", "CERBERUS 12GA", "CL-40", "DUAL BLADES", "FAMAS", "FCAR", "MODEL 1887", "P90", "PIKE-556", "R.357", "RIOT SHIELD"],
        "specializations": ["HEALING BEAM", "GUARDIAN TURRET", "DEMATERIALIZER"],
        "gadgets": ["APS TURRET", "BREACH DRILL", "DATA RESHAPER", "DEFIBRILATOR", "EXPLOSIVE MINE", "GAS MINE", "GLITCH TRAP", "JUMP PAD", "ZIPLINE", "PROXIMITY SENSOR"]
    },
    "Heavy": {
        "weapons": [".50 AKIMBO", "BFR TITAN", "FLAMETHROWER", "KS-23", "LEWIS GUN", "M134 MINIGUN", "M60", "MGL32", "SA1216", "SHAK-50", "SLEDGEHAMMER", "SPEAR"],
        "specializations": ["WINCH CLAW", "MESH SHIELD", "GOO GUN", "CHARGE 'N'SLAM"],
        "gadgets": ["ANTI-GRAVITY CUBE", "BARRICADE ", "C4", "DOME SHIELD", "HEALING EMITTER", "LOCKBOLT", "RPG-7"]
    }
}

# sdilene gadgety pro vsechny buildy
shared_gadgets = {"gadgets": ["FRAG GRENADE", "PYRO GRENADE", "SMOKE GRENADE", "FLASHBANG", "GAS GRENADE", "GOO GRENADE"]}


def choose_build():
    print("Choose your build:\n 1. Light\n 2. Medium\n 3. Heavy\n")
    while True:
        try:
            selected_build = int(input("Enter your build choice, type only the number of your choice: ").strip())
            if selected_build < 1 or selected_build > len(builds):
                print("Invalid choice. Please choose a number from 1 to 3.")
                continue
        except ValueError:
            print("Invalid input. Please enter a number (1, 2 or 3).")
            continue
        else:
            build = builds[selected_build - 1]  # převod čísla na string/jmeno buildu
            return build  # vrátí vybraný build   
        
def choose_weapon(build):
    print(f"Choose your weapon preferred weapons for {build}:")
    while True:
        try:
            weapons = loadouts[build]["weapons"]
            for i, weap in enumerate(weapons, 1):
                print(f"{i}. {weap}")
            selected_weapon = int(input("Enter your weapon choice, type only the number of your choice: "))
            if selected_weapon < 1 or selected_weapon > len(weapons):
                print("Invalid choice. Please choose valid number.")
                continue
        except ValueError:
            print("Invalid weapon name. Please enter a valid weapon name from the list.")
        else:
            weapon = weapons[selected_weapon - 1] # prevod cisla na string/jmeno zbrane
            return weapon     
        
def choose_specialization(build):
    print(f"Choose your preferred specialization for {build}:")
    while True:
        try:
            specializations = loadouts[build]["specializations"]
            for i, spec in enumerate(specializations, 1):
                print(f"{i}. {spec}")
            selected_specialization = int(input("Enter your specialization choice, type only the number of your choice: "))
            if selected_specialization < 1 or selected_specialization > len(specializations):
                print("Invalid choice. Please choose valid number.")
                continue
        except ValueError:
            print("Invalid specialization number. Please enter a valid specialization number from the list. ")
        else:
            specialization = specializations[selected_specialization - 1] # prevod cisla na specializaci
            return specialization
        
def choose_gadgets(build):
    print(f"Choose your preferred gadget for {build}:")
    while True:
        try:
            gadget = loadouts[build]["gadgets"] + shared_gadgets["gadgets"]
            for i, gadg in enumerate(gadget, 1):
                print(f"{i}. {gadg}")
            selected_gadget = int(input("Enter your gadget choice, type only the number of your choice: "))
            if selected_gadget < 1 or selected_gadget > len(gadget):
                print("Invalid choice. Please choose valid number.")
                continue
        except ValueError:
            print("Invalid gadget number. Please enter a valid gadget number from the list. ")
        else:
            gadget = gadget[selected_gadget - 1] # prevod cisla na gadget
            return gadget
        
def choose_multiple_gadgets(build):
    chosen_gadgets = []
    available = loadouts[build]["gadgets"] + shared_gadgets["gadgets"]
    
    while len(chosen_gadgets) < 3:
        gadget = choose_gadgets(build) # vybere 1 gadget 
        if gadget in chosen_gadgets:
            print("You already chose this gadget, please choose different one. ")
            continue
        chosen_gadgets.append(gadget)
        
        if len(chosen_gadgets) < 3:
            again = input("Do you want to choose another gadget? ")
            if again == "yes":
                continue
            elif again == "no":
                #dopocitej zbytek nahodne
                remaining = 3 - len(chosen_gadgets)
                random_gadgets = random.sample(
                    [g for g in available if g not in chosen_gadgets],
                    remaining
                )
                chosen_gadgets.extend(random_gadgets)
                break
            else:
                print("I did not understand your answer. Please type 'yes' or 'no'. ")
    return chosen_gadgets

def random_build_validation():
    build_choice = input("Do you want to choose your build? Type 'yes' or 'no'. ")
    build = ""
    if build_choice == "yes":
        build = choose_build()
    elif build_choice == "no":
        build = random.choice(builds)
    else:
        print("I did not understand your answer. Please type 'yes' or 'no'. ")
    return build
        
def random_weapon_validation(build):
    weapon_choice = input("Do you want to choose your weapon? Type 'yes' or 'no'. ")
    weapon_valid = ""
    if weapon_choice == "yes":
        weapon_valid = choose_weapon(build)
    elif weapon_choice == "no":
        weapon_valid = random.choice(loadouts[build]["weapons"])
    else:
        print("I did not understand your answer. Please type 'yes' or 'no'. ")
    return weapon_valid

def random_specialization_validation(build):
    specialization_choice = input("Do you want to choose your specialization? Type 'yes' or 'no'. ")
    specialization_valid = ""
    if specialization_choice == "yes":
        specialization_valid = choose_specialization(build)
    elif specialization_choice == "no":
        specialization_valid = random.choice(loadouts[build]["specializations"])
    else:
        print("I did not understand your answer, please type in 'yes' or 'no'. ")
    return specialization_valid

def random_gadget_validation(build):
    gadget_choice = input("Do you want to choose your gadget? Type 'yes' or 'no'. ")
    gadget_valid = ""
    if gadget_choice == "yes":
        gadget_valid = choose_multiple_gadgets(build)
    elif gadget_choice == "no":
        gadget_valid = random.sample(loadouts[build]["gadgets"] + shared_gadgets["gadgets"], 3)
    else:
        print("I did not understand your answer, please type in 'yes' or 'no'. ")
    return gadget_valid

def generate_loadout():
    mode = input("Type random for a completely random loadout or mix to specify your build: ").strip().lower()
    if mode == "random":
        build = random.choice(builds)
        weapon = random.choice(loadouts[build]["weapons"])
        specialization = random.choice(loadouts[build]["specializations"])
        gadget = random.sample(loadouts[build]["gadgets"] + shared_gadgets["gadgets"], 3)
    elif mode == "mix":
        build = random_build_validation()
        weapon = random_weapon_validation(build)
        specialization = random_specialization_validation(build)
        gadget = random_gadget_validation(build)
    else:
        print("Invalid input. Please type 'random' or 'mix'.")
        return generate_loadout()
    print(f"\nYour random loadout is:\nBuild: {build}\nWeapon: {weapon}\nSpecialization: {specialization}\nGadgets: {', '.join(gadget)}\n")

generate_loadout()

while True:
    again = input("Do you want to generate another loadout? (yes/no): ").strip().lower()
    if again == "yes":
        generate_loadout()
    elif again == "no":
        print("Thanks for using the Random Loadout Generator! Goodbye!")
        break
    else:
        print("I didn't understand that. Please type 'yes' or 'no'.")
