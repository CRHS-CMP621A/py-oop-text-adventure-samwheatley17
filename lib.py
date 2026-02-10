class v2:
    def __init__(self, x,y):
        self.x = x
        self.y = y

    def __add__(self, vec):

        if not isinstance(vec, v2):
            return NotImplemented

        return v2(self.x + vec.x, self.y + vec.y)

    def __sub__(self, vec):
        if not isinstance(vec, v2):
            return NotImplemented

        return v2(self.x - vec.x, self.y - vec.y)

    
    def __mul__(self, vec):

        if isinstance(vec, v2):
            return v2(self.x * vec.x, self.y * vec.y)
        else:
            return v2(self.x * vec, self.y * vec)

    def __eq__(self, vec):
        if (self.x == vec.x) and (self.y == vec.y):
            return True
        return False
    
    def __str__(self) -> str:
        return str(self.x) + ", " + str(self.y)
    
    def __hash__(self):
        return self.x*73856093+self.y 
        #probably not the best way to do it but since im not going to have 73856093 rooms its fine
        #note its a prime number incase I end up using exponentials for other projects in the future