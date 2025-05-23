



class Player:
    def __init__(self):
        self.argent = 10000000


    def get_argent(self):
        return self.argent

    def depense(self,cout):
        self.argent -= cout

    def gain(self, revenu):
        self.argent += revenu