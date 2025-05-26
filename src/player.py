

class Player:
    def __init__(self):
        self.argent = 10000000
        self.gemme = 0

    def get_argent(self):
        return self.argent

    def depense(self,cout):
        if self.cout <= self.argent:
            self.argent -= cout
            return True
        else:
            return False

    def gain(self, revenu):
        self.argent += revenu


    def get_gemme(self):
        return self.gemme
    
    def win_gemme(self, gain):
        self.gemme += gain

    def loose_gemme(self, cout):
        if self.cout <= self.gemme:
            self.gemme -= cout
            return True
        else:
            return False

