from math import sqrt

G = 1.0 

def calculate_force(body1, body2):
    r = sqrt((body1.posx-body2.posx)**2 + (body1.posy-body2.posy)**2)
    # Unit vectors
    rx = -(body1.posx-body2.posx)/r
    ry = -(body1.posy-body2.posy)/r

    # Calculate forces
    F = (G*body1.mass*body2.mass)/(r**2)
    Fx = F*rx
    Fy = F*ry

    # Return component forces
    return (Fx,Fy)