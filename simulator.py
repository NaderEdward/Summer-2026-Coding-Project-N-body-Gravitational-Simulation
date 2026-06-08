from force_calculator import calculate_force
from math import sqrt

G = 1.5 
dt = 0.0001

class Simulator:
    def __init__(self, N, MaxTime, Bodies):
        self.body_count = N
        self.Bodies = Bodies
        self.time = 0
        self.MaxTime = MaxTime
        self.TotalEnergy = 0
        
    def step(self):
        # Reset forces
        for i in range(self.body_count):
            self.Bodies[i].forcex = 0
            self.Bodies[i].forcey = 0
        
        # Accumulate forces
        for i in range(self.body_count):
            for j in range(self.body_count):
                if i != j:
                    Fx, Fy = calculate_force(self.Bodies[i], self.Bodies[j])
                    self.Bodies[i].forcex = self.Bodies[i].forcex + Fx
                    self.Bodies[i].forcey = self.Bodies[i].forcey + Fy
        
        for i in range(self.body_count):
            # Update accelerations
            self.Bodies[i].set_acceleration(self.Bodies[i].forcex / self.Bodies[i].mass, self.Bodies[i].forcey / self.Bodies[i].mass)
            # Update positions 
            self.Bodies[i].update_position_verlet()

        self.time += dt
        
    def run(self):
        while self.time < self.MaxTime:
            PosEnergy = 0
            SubEnergy = 0
            for i in range(self.body_count):
                Vx = (self.Bodies[i].posx-self.Bodies[i].pposx)/dt
                Vy = (self.Bodies[i].posy-self.Bodies[i].pposy)/dt
                Velocity = sqrt(Vx**2 + Vy**2)
                PosEnergy += 0.5*self.Bodies[i].mass*(Velocity**2)
            for i in range(self.body_count):
                for j in range(self.body_count):
                    if i < j:
                        r = sqrt((self.Bodies[i].posx-self.Bodies[j].posx)**2 + (self.Bodies[i].posy-self.Bodies[j].posy)**2)
                        SubEnergy += (G*self.Bodies[i].mass*self.Bodies[j].mass)/r
            self.TotalEnergy = PosEnergy - SubEnergy
            if self.time == 0:
                print(f"Total System Energy at Start: {self.TotalEnergy}")
            self.step()
