class action():
    def __init__(self, name, actionString, failString, eval, callback, oneTimeUse = False):
        self.name = name
        self.actionString = actionString
        self.failString = failString
        
        self.callback = callback

        self.oneTimeUse = oneTimeUse
        self.eval = eval

    def can(self):
        return self.eval()

    def use(self):
        self.callback()

        if self.oneTimeUse:
            del(self)
