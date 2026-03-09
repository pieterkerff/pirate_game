days_left = 30
gold = 50
name = ""
current_location = "Port Royale"
        

def sail_menu():
    global current_location, days_left
    
    print("Sail to:")
    if current_location == 'Port Royale':
        print("""1: Tortuga (2 Days)
2: Shipwreck Cove (3 Days)
3: Serpent's Key (5 Days)""")
    elif current_location == 'Tortuga':
        print("""1: Shipwreck Cove (3 Days)
2: Port Royale (2 Days)
3: Serpent's Key (7 Days)""")
    elif current_location == 'Shipwreck Cove':
        print("""1: Tortuga (2 Days)
2: Port Royale (3 Days)
3: Serpent's Key (5 Days)""")
    elif current_location == "Serpent's Key":
        print("""1. Port Royale (5 Days)
2. Shipwreck Cove (5 Days)
3. Tortuga (7 Days)""")
    print("4: Back")
        
    
    choice = input("Choose: ")
    
    if choice == '4':
        return
    
    if current_location == 'Port Royale':
        if choice == '1':
            current_location = 'Tortuga'
            days_left -= 2
        elif choice == '2':
            current_location = 'Shipwreck Cove'
            days_left -= 3
        elif choice == '3':
            current_location = "Serpent's Key"
            days_left -= 5
            
    elif current_location == 'Tortuga':
        if choice == '1':
            current_location = 'Shipwreck Cove'
            days_left -= 3
        elif choice == '2':
            current_location = 'Port Royale'
            days_left -= 2
        elif choice == '3':
            current_location = "Serpent's Key"
            days_left -= 7
            
    elif current_location == 'Shipwreck Cove':
        if choice == '1':
            current_location = 'Tortuga'
            days_left -= 2
        elif choice == '2':
            current_location = 'Port Royale'
            days_left -= 3
        elif choice == '3':
            current_location = "Serpent's Key"
            days_left -= 5
    
    elif current_location == "Serpent's Key":
        if choice == '1':
            current_location = 'Port Royale'
            days_left -= 5
        elif choice == '2':
            current_location = 'Shipwreck Cove'
            days_left -= 5
        elif choice == '3':
            current_location = 'Tortuga'
            days_left -= 7
            
    else:
        print("Invalid input, please try again")


def action_menu():
    print(f"""\n{"-" * 15} {days_left} days left {"-" * 15}
Gold: {gold}
Location: {current_location}
1: Sail
2: Buy
3: Sell
4: Repair ship
5: Check trade routes
""")
    

def intro():
    name = input("What be your name for this adventure? ")

    print(f"""You are {name}, a humble citizen of port royale, living your life peacefully. 
One day you get summoned to the prison, your brother probably got drunk again, destroyed something and now you have to bail him out... again.
You arrive at the place, {gold} pieces of gold in your pockets to set him free, but the warden doesn't let you pass.
"He's done it this time {name}! Property damage in the hundreds, Assaults left and right and he tried to break into the local gunpowder reserve!
All in all a 1000 gold pieces should cover his bail, good luck getting that together in 30 days or your borhter will hang." """)
    print()
    print(f"""A 1000 gold piece!! thats impossible?! and in 30 days!?
"Better get started quickly" the warden says.
You remember your brother had a small vessel you could use to start trading some goods for money, you hope this will work.....""")


def main():
    intro()
    while days_left > 0:
        action_menu()
        user_choice = input("What do you want to do? ")
        
        if user_choice == '1':
            sail_menu()
        elif user_choice == '2':
            pass #buy menu
        elif user_choice == '3':
            pass #sell menu
        elif user_choice == '4':
            pass #repair menu
        elif user_choice == '5':
            pass #trade rout menu
        else:
            print("Invalid input, please choose again")
    
    print("The 30 days are up! Your borther faces his fate")



main()