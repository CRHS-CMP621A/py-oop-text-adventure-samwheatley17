class inventory():
    def __init__(self):
        self.items = []

    def __add__(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)

    def has(self, itemName):
        for item in self.items:
            if item.name == itemName:
                return True
        
        return False
            