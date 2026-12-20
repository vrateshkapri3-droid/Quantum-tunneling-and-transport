
# Theoretical Foundations

## 1. Introduction: Can an electron cross a potential barrier? (Thought experiment)
Imagine an electron moving towards a potential barrier.

What do you think will happen?

Classical mechanics, tells us that it is impossible for an electron to cross the barrier. It will be reflected. In other words, classically a particle cannot pass through a potential barrier when its energy is insufficient to overcome it.

But what happens if we look into this same question by the perspective of quantum mechanics?

Will it again be reflected, or is there any other possibility?

Here the things are different! Quantum mechanics gives us a totally different answer.

In classical mechanics, we describe an electron using a particle trajectory. In quantum mechanics, however, its state is described by a wavefunction.

Under suitable conditions, this wavefunction can penetrate the potential barrier and extend beyond it, resulting in a nonzero probability of finding the electron on the other side.

This means that even when the electron does not possess enough energy to overcome the barrier classically, there is still a finite probability that it can pass through it.

This phenomenon is known as **quantum tunnelling**.
![Classical vs Quantum Tunnelling](../image_portraying_the_adjacent_text..jpg)

It is totally different from our classical intuition and this is what makes quantum mechanics different from classical mechanics. Our intuitions doesn't work here.

In this project, we will investigate this phenomenon mathematically and computationally, gradually building our understanding towards quantum transport through nanoscale semiconductor structures.

## 2. Classical and Quantum Mechanical Description
### 2.1 Classical picture:
Imagine a particle of mass (m), which is moving along some direction (assume x-axis), a force is being applied to that object.
Once we know the postion of this object/particle i.e. x(t), we can determine everyhting related to this object by the help of Newtonian equations.   
For example;
Once we know position, we can figure out the velocity ($v=dx/dt$), the momentum ($p=mv$), the kinetic energy ($T=(1/2)mv^2$) and so on. **But the bigger question here is how to determine x(t)?** We apply **Newton's second law: $F=ma$** to determine the postion (x(t))!
### 2.2 Quantum Picture

Quantum mechanically, we approach this question in a different way. Here, we are looking at a particle's wavefunction $\Psi(x,t)$, and we obtain it by solving the **Schrödinger equation**:

$$
i\hbar\frac{\partial\Psi}{\partial t}=\hat{H}\Psi
$$

Here, $\hbar$ is the reduced Planck constant. It is basically Planck's constant divided by $2\pi$.

$$
\hbar=\frac{h}{2\pi}
\approx 1.055\times10^{-34}\ \mathrm{Js}
$$
### 2.3 Classical and Quantum Similarity

One important similarity between classical and quantum mechanics is that both describe how a system evolves with time.

**1. Classical Mechanics**

In classical mechanics, we consider an object as a particle having a definite position and velocity. Suppose the particle is initially at position $x(0)$. As time passes, its position changes according to the forces acting on it.

Thus, we can represent its evolution as:

$$
x(0)\longrightarrow x(t)
$$

This evolution is governed by Newton's laws of motion. By knowing the initial conditions and the forces acting on the particle, we can determine its position at a later time.

**2. Quantum Mechanics**

In quantum mechanics, we describe the system using a wavefunction rather than simply tracking the particle's position.

At the initial time, the wavefunction is represented by:

$$
\Psi(x,0)
$$

As time passes, the wavefunction undergoes an evolution, just as the position of a classical particle evolves with time.

We can represent this evolution as:
$$
\Psi(x,0)\longrightarrow\Psi(x,t)
$$

This evolution is governed by the time-dependent Schrödinger equation:

-\frac{\hbar^2}{2m}
\frac{\partial^2\Psi}{\partial x^2}
+V\Psi
$$

Therefore, while classical mechanics describes the evolution of a particle's position, quantum mechanics describes the evolution of its wavefunction.

**3. The Fundamental Difference**

Although both descriptions involve time evolution, the physical quantities are different.

In classical mechanics, $x(t)$ represents the definite position of the particle at a given time.

In quantum mechanics, $\Psi(x,t)$ is not the position of the particle. Instead, the squared magnitude of the wavefunction gives the probability density of finding the particle at a particular position and time:

$$
P(x,t)=|\Psi(x,t)|^2
$$

Thus, the main similarity is that both theories describe the time evolution of a system, while the main difference lies in what is being evolved and how we interpret it.

**Reference used: Introduction to quantum mechanics - Griffiths**



## 3. Time-Independent Schrödinger Equation

## 4. Potential Barriers and Potential Wells

## 5. Reflection and Transmission

## 6. Quantum Transport

## 7. Landauer Formalism

## 8. Semiconductor Heterostructures

## 9. Resonant Tunnelling

## 10. Resonant Tunnelling Diodes

## References
