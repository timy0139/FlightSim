
class Controller:
    def __init__(self, game):
        self.game = game

    def onLeftClick(self):
        pass

    def onRightClick(self):
        pass

    def onMouseWheel(self, eventY):
        if eventY > 0:  # Molette vers le haut
            self.game.map.zoom_in()
        elif eventY < 0:  # Molette vers le bas
            self.game.map.zoom_out()