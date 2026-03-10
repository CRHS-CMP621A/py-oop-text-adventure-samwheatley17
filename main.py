from room import room
from inventory import inventory
from action import action
from item import item
from lib import v2
from character import enemy

#im used to using vectors from other languages so I made a vec2 lib, probably going to just make
#a repo for it to reuse it.

dirlookup = {
    v2(0,1): 'north',
    v2(1,0): 'east',
    v2(0,-1): 'south',
    v2(-1,0): 'west'
}

rooms = {
    'kitchen': room('kitchen', "Kitchen", v2(0,1)),
    'office': room('office', 'Office', v2(1,0)),
    'safe': room('safe', "Safe", v2(1,1), True),
    'livingRoom': room('livingRoom', "Living Room", v2(0,0))
}

rooms['kitchen'].addRelation(rooms['livingRoom'])
rooms['livingRoom'].addRelation(rooms['office'])
rooms['office'].addRelation(rooms['safe'])

dave = enemy("dave", "a smelly zombie")

rooms['kitchen'].character = dave

inv = inventory()
key = item("key", "Key")
gold = item("gold", "Gold Bars!")

unlock = action("unlock", "Unlock the vault door.", "You require a key.", lambda: (inv.has("key")), lambda: rooms['safe'].unlock(), oneTimeUse=True)


rooms['livingRoom'].addItem(key)
rooms["office"].addAction(unlock)
rooms['safe'].addItem(gold)

location = 'kitchen'

while True:
    print("You are in the "+rooms[location].displayName+".")

    print("Inventory:")



    for i, item in enumerate(inv.items):
        print(str(i) + ". " + item.displayName)

    if len(inv) == 0:
        print("Empty")
    
    home = rooms[location]



    inputs = {}

    for room in home.relations:
        rel = room.position - home.position #vector relative
        inputs[dirlookup[rel]] = room
        print(room.displayName, 'is', dirlookup[rel], 'of', home.displayName + (room.locked and "[LOCKED]" or ""))

    options = []

    for item in home.items:
        options.append({
            "type": "item",
            "ref": item
        })

    for action in home.actions:
        options.append({
            "type": "action",
            "ref": action
        })
    
    if len(options) > 0:
        print("ACTIONS:")
        
        for i, option in enumerate(options):
            if option['type'] == "item":
                print(str(i) + ". " + "Pickup " + option['ref'].displayName)
            else:
                print(str(i) + ". " + option['ref'].actionString)



    dir = input("Enter a direction(north, east, south, west) to travel in: ")

    print("---------------------------------")

    dirint = 10

    try:
        dirint = int(dir)
    except:
        pass

    if dirint <= len(options)-1:
        for i, option in enumerate(options):
            if i == int(dir):
                if option['type'] == "item":
                    print("You pickup up the " + option['ref'].displayName)
                    inv + option['ref']

                    home.items.remove(option['ref'])
                else:
                    can = option['ref'].can()
                    if can:
                        print("You " + option['ref'].actionString)

                        if option['ref'].oneTimeUse:
                            home.actions.remove(option['ref'])

                        option['ref'].use()
                    else:
                        print(option['ref'].failString)
    elif dir in inputs:
        if inputs[dir].locked:
            print("The", inputs[dir].displayName, "is currently locked.")
        else:
            location = inputs[dir].name
    else:
        print("There is no room that way.")

    
        
    


    