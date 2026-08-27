from random import choice, randint


def create_game_board():
    num_floors = randint(3, 6)
    game_board = []
    for floor in range(num_floors):
        num_rooms = randint(1, 3)
        game_board.append([])
        for room in range(num_rooms):
            random_number = 1 #CHANGE BACK INTO RANDINT (1-3)
            if random_number == 1:
                random_enemy = choice(enemies)
                game_board[floor].append(random_enemy)
            elif random_number == 2:
                game_board[floor].append(health_potion)
            else:
                game_board[floor].append(None)
    return game_board

def fight(enemy,player):
    player_emoji= player["emoji"]
    enemy_emoji=enemy["emoji"]

    while True:
        print(f"{player['emoji']}'s health is {player['health']}'")
        print(f"{enemy['emoji']}'s health is {enemy['health']}'")
        input("Hit enter to attack: ")
        random_number=randint(1,3)
        if random_number==1:
            print(f"{player['emoji']} attack {enemy['emoji']}")
            enemy['health']-= player['attack_strength']
            
        elif random_number==2:
            print(f"{player['emoji']} attack {enemy['emoji']}")
            player['health']-=enemy['attack_strength']
        elif random_number==3:
            print("Nothing happend!")
        
        if player['health']<=0:
            print(f"{player['emoji']} was defeated!! AWH MAN :(")
            break
        if enemy['health']<=0:
            print(f"{enemy['emoji']} was defeated!! YIPPIE!")
            break


        


wizard = {
    "type": "enemy",
    "emoji": "🧙",
    "attack_strength": 20,
    "health": 80,
}

vampire = {
    "type": "enemy",
    "emoji": "🧛",
    "attack_strength": 30,
    "health": 70,
}

health_potion = {
    "amount": 50,
}

player = {
    "emoji": "",
    "attack_strength": 30,
    "health": 70,
}

player["emoji"] = input("Enter an emoji for your player: ")

enemies = [wizard, vampire]
game_board = create_game_board()


while True:
    if player['health']<=0:
        print("GAME OVER LOSER...")
        break
    num_floors = len(game_board)
    print(f"There are {num_floors} floors to explore.")

    floor_number = int(input("What floor do you want to travel to? "))
    try:
        floor = game_board[floor_number]
    except IndexError:
        print("Invalid floor number!")
        continue

    num_rooms = len(floor)
    print(f"There are {num_rooms} rooms on floor {floor_number}")

    room_number = int(input("What room do you want to explore? "))

    try:
        occupant = floor[room_number]
    except IndexError:
        print("Invalid room number!")
        continue

    floor[room_number] = None

    if occupant is None:
        print("There's nothing in this room.")
    elif occupant == health_potion:
        print("You found a health potion!")
        player["health"] += occupant["amount"]
    elif occupant["type"] == "enemy":
        print(f"You encountered a {occupant['emoji']}. Time to fight!")
        fight(occupant,player)
    keep_playing = input("Keep playing? (y/n) ")
    if keep_playing != "y":
        break
