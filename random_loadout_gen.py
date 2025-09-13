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

def generate_loadout():
    mode = input("Type random for a completely random loadout or mix to specify your build: ").strip().lower()
    if mode == "random":
        build = random.choice(builds)
    elif mode == "mix":
        print("Choose your build: 1. Light\n 2. Medium\n 3. Heavy\n")
        while True:
            selected_build = int(input("Enter your build choice, type only the number of your choice: ").strip().capitalize())
            selected_build = builds[selected_build - 1]  # Convert number to build name
            if selected_build in builds:
                break
            else:
                print("Invalid choice. Please choose from Light, Medium, or Heavy.")
        
        build = selected_build
        weapon = random.choice(loadouts[selected_build]["weapons"])
        specialization = random.choice(loadouts[selected_build]["specializations"])
        gadget = random.sample(loadouts[selected_build]["gadgets"] + shared_gadgets["gadgets"], 3)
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