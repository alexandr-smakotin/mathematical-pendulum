# Mathematical Pendulum Simulation in Python

## Overview

This project simulates the motion of a **double mathematical pendulum** using Python. The system is modeled as a set of constrained differential-algebraic equations (DAEs) and solved numerically using the **Rosenbrock (ROS1) method**.

The program computes the positions and velocities of two pendulum masses connected by rigid rods and visualizes the motion through an animation.

---

## Features

- Simulation of a double mathematical pendulum
- Numerical solution of constrained equations of motion
- Rosenbrock (ROS1) integration scheme for stiff systems
- User-defined physical parameters and initial conditions
- Real-time animation of the pendulum motion
- Adjustable visualization window

---

## Mathematical Model

The motion is described by:

- Cartesian coordinates of both masses
- Velocity components
- Lagrange multipliers enforcing the rod-length constraints

The state vector is

$$
u = [x_1,\; y_1,\; x_2,\; y_2,\; v_{1x},\; v_{1y},\; v_{2x},\; v_{2y},\; \lambda_1,\; \lambda_2]
$$

where

- $(x_1, y_1)$ — coordinates of the first mass
- $(x_2, y_2)$ — coordinates of the second mass
- $v_{1x}, v_{1y}$ — velocity components of the first mass
- $v_{2x}, v_{2y}$ — velocity components of the second mass
- $\lambda_1, \lambda_2$ — Lagrange multipliers

The rigid rods satisfy the constraints

- First rod:
  
   $$x_1^2 + y_1^2 = \ell_1^2$$

- Second rod:
  
   $$(x_2 - x_1)^2 + (y_2 - y_1)^2 = \ell_2^2$$

---

## Numerical Method

The system is integrated using the **first-order Rosenbrock (ROS1) method** with a complex coefficient

$$
\alpha = \frac{1+i}{2}.
$$

At each time step, the program solves a linear system involving the Jacobian matrix of the differential equations.

---

## Project Structure

```
project/
│
├── pendulum.py        # Main simulation script
├── README.md
```

---

## Requirements

Install the required Python packages:

```bash
pip install numpy matplotlib celluloid ipython
```

---

## How to Run

Execute the script:

```bash
python pendulum.py
```

The program will ask for:

- Initial coordinates of both masses
- Initial velocity components
- Lengths of both rods
- Masses
- Plot boundaries for animation

Example:

```
Initial x-coordinate of the first mass: 0.5
Initial y-coordinate of the first mass: -0.87
Initial x-coordinate of the second mass: 1.0
Initial y-coordinate of the second mass: -1.73

Length of first rod: 1
Length of second rod: 1

Mass of first body: 1
Mass of second body: 1
```

---

## Output

The program computes the pendulum trajectory over the specified simulation time and displays an animation showing:

- the fixed suspension point,
- both rods,
- the two masses,
- the motion of the double pendulum.

---

## Libraries Used

- NumPy — numerical computations
- Matplotlib — plotting and animation
- Celluloid — animation generation
- IPython — interactive plotting

---

## Possible Improvements

- Save animations as GIF or MP4
- Plot trajectories of the masses
- Compute kinetic and potential energy
- Compare different numerical integration methods
- Add a graphical user interface (GUI)
- Improve input validation
- Allow parameter configuration through a file

---

## Author

Created as a numerical simulation project demonstrating the solution of constrained mechanical systems using Python and the Rosenbrock method.
