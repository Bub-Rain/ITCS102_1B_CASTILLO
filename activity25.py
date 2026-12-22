
# ===== DATA =====

goku = ["Saiyan who protects Earth", "Super Saiyan"]
vegeta = ["Prince of the Saiyans", "Final Flash"]
gon = ["Young Hunter searching for his father", "Jajanken"]
killua = ["Assassin from the Zoldyck family", "Godspeed"]
edward = ["State Alchemist searching for his brother's body", "Alchemy"]
alphonse = ["Boy whose soul is bound to armor", "Alchemy"]

yuji = ["Jujutsu sorcerer who ate Sukuna's finger", "Divergent Fist"]
gojo = ["Strongest modern sorcerer", "Limitless and Six Eyes"]
denji = ["Devil hunter who becomes Chainsaw Man", "Chainsaw transformation"]
power = ["Blood Fiend working with Public Safety", "Blood manipulation"]
frieren = ["Elven mage who lived for over a thousand years", "Offensive magic"]
fern = ["Human mage trained by Frieren", "Zoltraak"]

dragon_ball = {"Goku": goku, "Vegeta": vegeta}
hunter_x_hunter = {"Gon": gon, "Killua": killua}
fullmetal = {"Edward": edward, "Alphonse": alphonse}

jujutsu = {"Yuji": yuji, "Gojo": gojo}
chainsaw = {"Denji": denji, "Power": power}
frieren_anime = {"Frieren": frieren, "Fern": fern}

old_anime = {
    "Dragon Ball": dragon_ball,
    "Hunter x Hunter": hunter_x_hunter,
    "Fullmetal Alchemist": fullmetal
}

new_anime = {
    "Jujutsu Kaisen": jujutsu,
    "Chainsaw Man": chainsaw,
    "Frieren": frieren_anime
}

anime = {"Old Anime": old_anime, "New Anime": new_anime}


# ===== FUNCTIONS =====

def choose(dictionary, label):
    options = list(dictionary.keys())

    for i in range(len(options)):
        print(i + 1, "-", options[i])

    while True:
        try:
            choice = int(input("Enter " + label + " number: "))

            if choice >= 1 and choice <= len(options):
                return options[choice - 1]
            else:
                print("Invalid choice.")

        except ValueError:
            print("Numbers only.")


def show_character(name, info):
    print("\nCharacter:", name)
    print("Description:", info[0])
    print("Power:", info[1])


def visit_anime():
    print("\nChoose a category:")
    category = choose(anime, "category")

    print("\nChoose an anime from", category)
    title = choose(anime[category], "anime")

    characters = anime[category][title]

    print("\nCharacters in", title)

    for name in characters:
        print("-", name)

    name = input("\nEnter character name: ")

    if name in characters:
        show_character(name, characters[name])
    else:
        print("Character not found.")


def show_all():
    for category in anime:
        print("\n", category)

        for title in anime[category]:
            print("\n", title)

            for name in anime[category][title]:
                show_character(name, anime[category][title][name])


def count_characters():
    count = 0

    for category in anime:
        for title in anime[category]:
            count = count + len(anime[category][title])

    return count


def search_character():
    name = input("Enter character name: ")
    found = False

    for category in anime:
        for title in anime[category]:
            characters = anime[category][title]

            if name in characters:
                print("\nFound in:", title)
                print("Category:", category)
                show_character(name, characters[name])
                found = True

    if found == False:
        print("Character not found.")


def add_character():
    print("\nChoose a category:")
    category = choose(anime, "category")

    print("\nChoose an anime:")
    title = choose(anime[category], "anime")

    name = input("Enter character name: ")
    description = input("Enter character description: ")
    power = input("Enter character power: ")

    anime[category][title][name] = [description, power]

    print("\nCharacter successfully added!")


# ===== MAIN PROGRAM =====

while True:
    print("\n===== ANIME DATABASE =====")
    print("1. Visit an anime")
    print("2. Show all characters")
    print("3. Search character")
    print("4. Add character")
    print("5. Count characters")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        visit_anime()

    elif choice == "2":
        show_all()

    elif choice == "3":
        search_character()

    elif choice == "4":
        add_character()

    elif choice == "5":
        print("Total characters:", count_characters())

    elif choice == "6":
        print("Sayonara!")
        break

    else:
        print("Invalid choice. Try again.")
