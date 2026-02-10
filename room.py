from lib import v2

class room:
    def __init__(self, name, displayName, position):
        self.name = name
        self.displayName = displayName
        self.position = position
        self.relations = []

    
    def addRelation(self, reference, isFirst = True):
        self.relations.append(reference)

        if isFirst:
            reference.addRelation(self, isFirst=False)

    def getRelations(self):
        
        return self.relations
    

        