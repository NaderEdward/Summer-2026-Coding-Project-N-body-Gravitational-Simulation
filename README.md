# N-Body Gravitational Simulator

This is a personal project I created to simulate and visualize the gravitational interactions of multiple celestial bodies in real-time. The simulator uses physics-based calculations and the Verlet integration method to accurately model orbital mechanics and collision dynamics.

I built this project to deepen my understanding of the interconnections between computer science, mathematics, and physics — applying numerical methods, OOP design principles, and visualization techniques to solve a complex physical problem.

## Features

- **Gravitational Force Calculation**
The force_calculator module computes pairwise gravitational forces between all bodies using Newton's law of universal gravitation. It calculates both force magnitude and directional components, returning acceleration vectors that drive the simulation forward.

- **Verlet Integration**
The Body class implements the Verlet integration algorithm for position updates. This method is numerically stable and energy-conserving, making it ideal for long-duration orbital simulations. Positions are updated using previous positions and current accelerations without explicitly tracking velocities.

- **N-Body Simulation Engine**
The Simulator class orchestrates the entire simulation loop. It manages all bodies, accumulates gravitational forces across all pairs, updates accelerations, and advances the system through time. The modular design allows for easy parameter adjustment and energy tracking.

- **Real-Time Visualization**
The visualization module uses VPython to render bodies as spheres and update their positions in 3D space at each timestep. The system supports custom visual radii, mass values, and initial orbital velocities for each body.

- **Energy Conservation Tracking**
The simulator calculates and displays total system energy (kinetic + potential) at the start of the simulation, providing a checkpoint for validating numerical accuracy and identifying energy drift over time.

- **Collision Detection and Response**
The system detects when bodies overlap and applies a simple elastic collision response, exchanging velocities between colliding bodies and separating them to prevent repeated collisions.

## Architecture

**body.py** — Defines the Body class, which stores mass, position, previous position, acceleration, and force. Implements the Verlet position update method.

**force_calculator.py** — Contains the calculate_force function that computes gravitational force components between two bodies using Newton's law and unit vectors.

**simulator.py** — Houses the Simulator class, which manages all bodies and orchestrates each simulation timestep by resetting forces, calculating pairwise interactions, updating accelerations, and advancing positions.

**visualization.py** — Handles real-time 3D rendering with VPython, user input for body parameters, sphere object management, collision detection, and visual updates each frame.

## Coding Languages & Libraries Used

I used **Python** as the primary language for all physics calculations, numerical integration, and simulation logic. **VPython** is used for 3D visualization and real-time rendering of the orbital system. The math module provides utilities for distance calculations and vector operations.

## Key Technical Concepts

- **Verlet Integration** — A numerical method that updates positions based on previous positions and accelerations, eliminating the need to track velocities explicitly and improving energy conservation.
- **Gravitational Force** — Implemented via Newton's law of universal gravitation: F = (G·m₁·m₂) / r²
- **O(n²) Complexity** — The simulator calculates forces between all pairs of bodies, resulting in quadratic time complexity per timestep.
- **Orbital Mechanics** — Initial velocities are supplied as orbital velocities perpendicular to the position vector, enabling stable circular or elliptical orbits.

## Acknowledgements

- [CS50X for foundational programming and problem-solving](https://cs50.harvard.edu/x/2024/)
- [CS50P for Python-focused programming](https://cs50.harvard.edu/python)
- [AS-Level Computer Science & Physics for core physics concepts](https://www.aqa.org.uk/)
- [A-Level Mathematics for advanced numerical methods](https://www.aqa.org.uk/)
- [VPython documentation for 3D visualization](https://vpython.org/)

## Authors

- [@NaderEdward](https://github.com/NaderEdward)
