from room import room
from lib import v2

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
    'livingRoom': room('livingRoom', "Living Room", v2(0,0))
}

rooms['kitchen'].addRelation(rooms['livingRoom'])
rooms['livingRoom'].addRelation(rooms['office'])

location = 'kitchen'

while True:
    print("You are in the "+rooms[location].displayName+".")
    
    home = rooms[location]

    inputs = {}

    for room in home.relations:
        rel = room.position - home.position #vector relative
        inputs[dirlookup[rel]] = room
        print(room.displayName, 'is', dirlookup[rel], 'of', home.displayName)


    dir = input("Enter a direction(north, east, south, west) to travel in: ")

    print("---------------------------------")

    if dir in inputs:
        location = inputs[dir].name
    else:
        print("There is no room that way.")

    
        
    


    