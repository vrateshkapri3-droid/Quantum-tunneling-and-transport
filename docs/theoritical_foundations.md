
# Theoretical Foundations

## 1. Introduction: Can an Electron Cross a Potential Barrier? (Thought Experiment)

Imagine an electron moving towards a potential barrier.

What do you think will happen?

According to classical mechanics, it is impossible for an electron to cross the barrier if its kinetic energy is insufficient to overcome the potential energy barrier. It will be reflected.

But what happens if we look at this same question from the perspective of quantum mechanics?

Will it again be reflected, or is there another possibility?

Here, things are different! Quantum mechanics gives us a different answer. In classical mechanics, we describe an electron using a particle trajectory. In quantum mechanics, however, its state is described by a wavefunction.

Under suitable conditions, this wavefunction can penetrate the potential barrier and extend beyond it, resulting in a nonzero probability of finding the electron on the other side.

This means that even when the electron does not possess enough energy to overcome the barrier classically, there is still a finite probability that it can pass through it.

This phenomenon is known as **quantum tunnelling**.

![Classical vs Quantum Tunnelling](../classical_vs_quantum.png)

This is very different from our classical intuition, and it is one of the fascinating features of quantum mechanics. Our classical intuition does not always work at the quantum scale.

In this project, we will investigate this phenomenon mathematically and computationally, gradually building our understanding towards quantum transport through nanoscale semiconductor structures.

---

## 2. Classical and Quantum Mechanical Description

### 2.1 Classical Picture

Imagine a particle of mass \(m\), moving along a particular direction (assume the x-axis), under the influence of a force.

Once we know the position of this particle, represented by \(x(t)\), we can determine other physical quantities associated with it using classical mechanics.

For example, knowing the position as a function of time allows us to determine:

- Velocity: \(v = \frac{dx}{dt}\)
- Momentum: \(p = mv\)
- Kinetic Energy: \(T = \frac{1}{2}mv^2\)

But the bigger question here is: **How do we determine \(x(t)\)?**

We apply **Newton's second law**:

\[
F = ma
\]

By solving this equation with appropriate initial conditions, we can determine the position of the particle at a later time.

### 2.2 Quantum Picture

Quantum mechanically, we approach this question differently.

Instead of describing the particle using a definite trajectory, we describe its state using a wavefunction:

\[
\Psi(x,t)
\]

We obtain this wavefunction by solving the **time-dependent Schrödinger equation**:

\[
i\hbar\frac{\partial\Psi}{\partial t}
=
\hat{H}\Psi
\]

Here, \(\hat{H}\) is the Hamiltonian operator, representing the total energy of the quantum system.

Also, \(\hbar\) is the reduced Planck constant. It is Planck's constant divided by \(2\pi\).

\[
\hbar = \frac{h}{2\pi}
\approx 1.055\times10^{-34}\ \mathrm{J\,s}
\]

### 2.3 Classical and Quantum Similarity

One important similarity between classical and quantum mechanics is that both describe how a system evolves with time.

**1. Classical Mechanics**

In classical mechanics, we consider an object as a particle having a definite position and velocity. Suppose the particle is initially at position \(x(0)\). As time passes, its position changes according to the forces acting on it.

Thus, we can represent its evolution as:

\[
x(0)\longrightarrow x(t)
\]

This evolution is governed by Newton's laws of motion. By knowing the initial conditions and the forces acting on the particle, we can determine its position at a later time.

**2. Quantum Mechanics**

In quantum mechanics, we describe the system using a wavefunction rather than simply tracking the particle's position.

At the initial time, the wavefunction is represented by:

\[
\Psi(x,0)
\]

As time passes, the wavefunction undergoes an evolution, just as the position of a classical particle evolves with time.

We can represent this evolution as:

\[
\Psi(x,0)\longrightarrow\Psi(x,t)
\]

This evolution is governed by the **time-dependent Schrödinger equation**.

For a particle of mass \(m\) moving in one dimension under a time-independent potential \(V(x)\), the equation takes the following form:

\[
\boxed{
i\hbar\frac{\partial\Psi(x,t)}{\partial t}
=
-\frac{\hbar^2}{2m}
\frac{\partial^2\Psi(x,t)}{\partial x^2}
+
V(x)\Psi(x,t)
}
\]

The terms on the right-hand side represent the kinetic and potential energy contributions, respectively.

Therefore, while classical mechanics describes the evolution of a particle's position, quantum mechanics describes the evolution of its wavefunction.

**3. The Fundamental Difference**

Although both descriptions involve time evolution, the physical quantities are different.

In classical mechanics, \(x(t)\) represents the definite position of the particle at a given time.

In quantum mechanics, \(\Psi(x,t)\) is not the position of the particle. Instead, the squared magnitude of the wavefunction gives the **probability density** of finding the particle at a particular position and time:

\[
P(x,t)=|\Psi(x,t)|^2
\]

More precisely, the probability of finding the particle between positions \(x\) and \(x+dx\) is:

\[
dP=|\Psi(x,t)|^2\,dx
\]

For a normalized wavefunction:

\[
\int_{-\infty}^{\infty}|\Psi(x,t)|^2\,dx=1
\]

Thus, the main similarity is that both theories describe the time evolution of a system, while the main difference lies in what is being evolved and how we interpret it.

**Reference used:** *Introduction to Quantum Mechanics* — David J. Griffiths.

---

## 3. Time-Independent Schrödinger Equation

## 4. Potential Barriers and Potential Wells

## 5. Reflection and Transmission

## 6. Quantum Transport

## 7. Landauer Formalism

## 8. Semiconductor Heterostructures

## 9. Resonant Tunnelling

## 10. Resonant Tunnelling Diodes

## References
