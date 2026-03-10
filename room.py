from lib import v2

class room:
    def __init__(self, name, displayName, position, isLocked = False):
        self.name = name
        self.displayName = displayName
        self.position = position
        self.locked = isLocked
        self.relations = []
        self.actions = []
        self.items = []
        self.character = None

    def unlock(self):
        self.locked = False

    def addItem(self, item):
        self.items.append(item)
        
    def addAction(self, action):
        self.actions.append(action)

    def addRelation(self, reference, isFirst = True):
        self.relations.append(reference)

        if isFirst:
            reference.addRelation(self, isFirst=False)

    def getRelations(self):
        
        return self.relations
    

        