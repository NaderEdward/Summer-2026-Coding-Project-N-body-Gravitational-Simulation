dt = 0.0001

class Body:
    def __init__(self, mass, posx, posy, pposx, pposy):
        self.mass = mass
        self.posx = posx
        self.posy = posy
        self.pposx = pposx
        self.pposy = pposy
        self.forcex = 0
        self.forcey = 0
        self.ax = 0
        self.ay = 0

    def set_acceleration(self, ax, ay):
        self.ax = ax
        self.ay = ay

    def update_position_verlet(self):
        # Update x position
        x_temp = self.posx
        self.posx = 2*(self.posx) - self.pposx + self.ax*dt**2
        self.pposx = x_temp
        # Update y position
        y_temp = self.posy
        self.posy = 2*(self.posy) - self.pposy + self.ay*dt**2
        self.pposy = y_temp
