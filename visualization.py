from vpython import canvas, sphere, vector, rate, color
from simulator import Simulator
from body import Body
from math import sqrt

dt = 0.0001

# VPython setup
scene = canvas(title="N-Body Gravitational Simulator", width=800, height=800)
scene.background = color.black
scene.range = 15  # Adjust based on your orbital distances

N = int(input("Number of bodies to be simulated: " ))
MaxTime = float(input(f"Input max runtime of simulation: "))

# Create bodies

# body1 = Body(3, 1, 0, 1, (-0.2 * dt))
# body2 = Body(3, -1, 0, -1, (0.2 * dt))

Bodies = [] # body1, body2
radii = []  # 0.5, 0.5

for i in range(N):
    mass = float(input(f"Input mass of body {i+1}: "))
    posx = float(input(f"Input initial x position of body {i+1}: "))
    v_orbital = float(input(f"Input inital velocity of body {i+1}: "))
    radius = float(input(f"Input visual radius of body {i+1}: "))
    # Add body
    Bodies.append(Body(mass, posx, 0, posx, (-v_orbital * dt)))
    # Add radius
    radii.append(radius)

# Create VPython sphere objects
vpython_bodies = []

for i, body in enumerate(Bodies):
    print(f"Body {i}: pos=({body.posx}, {body.posy})")
    sphere_obj = sphere(pos=vector(body.posx, body.posy, 0), 
                        radius=radii[i])
    vpython_bodies.append(sphere_obj)
    print(f"VPython sphere {i} created at {sphere_obj.pos}")

# Run simulator
simulator = Simulator(N, MaxTime, Bodies)

step_count = 0
while simulator.time < simulator.MaxTime:
    rate((100000/5))  # Control frame rate (adjust as needed)
    
    simulator.step()
    
    # Update VPython sphere positions
    for i, body in enumerate(Bodies):
        vpython_bodies[i].pos = vector(body.posx, body.posy, 0)
    # Detect collisions and handle elastic response
    for i in range(len(Bodies)):
        for j in range(len(Bodies)):
            if i < j:
                distance = sqrt((Bodies[i].posx-Bodies[j].posx)**2 + (Bodies[i].posy-Bodies[j].posy)**2)
                if distance <= 0.5:
                    # Get velocities from Verlet positions
                    v1x = (Bodies[i].posx - Bodies[i].pposx) / dt
                    v1y = (Bodies[i].posy - Bodies[i].pposy) / dt
                    v2x = (Bodies[j].posx - Bodies[j].pposx) / dt
                    v2y = (Bodies[j].posy - Bodies[j].pposy) / dt
                    
                    # For equal masses, velocities exchange
                    Bodies[i].pposx = Bodies[i].posx - v2x * dt
                    Bodies[i].pposy = Bodies[i].posy - v2y * dt
                    Bodies[j].pposx = Bodies[j].posx - v1x * dt
                    Bodies[j].pposy = Bodies[j].posy - v1y * dt
                    
                    # Separate bodies to avoid repeated collisions
                    overlap = 0.1 - distance
                    Bodies[i].posx += overlap
                    Bodies[j].posx -= overlap

    step_count += 1
    if step_count % 1000 == 0:
        print(f"Time: {simulator.time:.4f}")

print(f"Simulation complete. Final time: {simulator.time}")