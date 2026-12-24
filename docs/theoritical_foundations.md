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

Imagine a particle of mass $m$, moving along a particular direction (assume the x-axis), under the influence of a force.

Once we know the position of this particle, represented by $x(t)$, we can determine other physical quantities associated with it using classical mechanics.

For example, knowing the position as a function of time allows us to determine:

- Velocity: $v = \frac{dx}{dt}$
- Momentum: $p = mv$
- Kinetic Energy: $T = \frac{1}{2}mv^2$

But the bigger question here is: **How do we determine $x(t)$?**

We apply **Newton's second law**:

$$
F = ma
$$


By solving this equation with appropriate initial conditions, we can determine the position of the particle at a later time.

### 2.2 Quantum Picture

Quantum mechanically, we approach this question differently.

Instead of describing the particle using a definite trajectory, we describe its state using a wavefunction:

$$
\Psi(x,t)
$$


We obtain this wavefunction by solving the **time-dependent Schrödinger equation**:

$$
i\hbar\frac{\partial\Psi}{\partial t} = \hat{H}\Psi
$$


Here, $\hat{H}$ is the Hamiltonian operator, representing the total energy of the quantum system.

Also, $\hbar$ is the reduced Planck constant. It is Planck's constant divided by $2\pi$.

$$
\hbar = \frac{h}{2\pi} \approx 1.055\times10^{-34}\ \mathrm{J\,s}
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


This evolution is governed by the **time-dependent Schrödinger equation**.

For a particle of mass $m$ moving in one dimension under a time-independent potential $V(x)$, the equation takes the following form:

$$
\boxed{ i\hbar\frac{\partial\Psi(x,t)}{\partial t} = -\frac{\hbar^2}{2m} \frac{\partial^2\Psi(x,t)}{\partial x^2} + V(x)\Psi(x,t) }
$$


The terms on the right-hand side represent the kinetic and potential energy contributions, respectively.

Therefore, while classical mechanics describes the evolution of a particle's position, quantum mechanics describes the evolution of its wavefunction.

**3. The Fundamental Difference**

Although both descriptions involve time evolution, the physical quantities are different.

In classical mechanics, $x(t)$ represents the definite position of the particle at a given time.

In quantum mechanics, $\Psi(x,t)$ is not the position of the particle. Instead, the squared magnitude of the wavefunction gives the **probability density** of finding the particle at a particular position and time:

$$
P(x,t)=|\Psi(x,t)|^2
$$


More precisely, the probability of finding the particle between positions $x$ and $x+dx$ is:

$$
dP=|\Psi(x,t)|^2\,dx
$$


For a normalized wavefunction:

$$
\int_{-\infty}^{\infty}|\Psi(x,t)|^2\,dx=1
$$


Thus, the main similarity is that both theories describe the time evolution of a system, while the main difference lies in what is being evolved and how we interpret it.

**Reference used:** *Introduction to Quantum Mechanics* — David J. Griffiths.

---
## 3. Schrödinger Equation

### 3.1 Introduction and Physical Motivation

Classical mechanics provides a framework for describing the motion of macroscopic objects through quantities such as position, velocity, momentum and energy. However, as experiments began revealing the behaviour of matter and radiation at microscopic scales, it became evident that classical mechanics alone could not explain all physical phenomena.

An important step towards understanding this behaviour came from Louis de Broglie, who proposed that matter, just like light, exhibits wave-like properties. According to his hypothesis, a particle with momentum $p$ is associated with a wavelength given by

$$
\boxed{\lambda = \frac{h}{p}}
$$

where $h$ is Planck's constant and $p$ is the momentum of the particle.

This proposal introduced the concept of matter waves and raised an important question: **If particles exhibit wave-like behaviour, how can we mathematically describe and predict their behaviour?**

A mathematical framework was therefore needed to describe the quantum state of a particle and its behaviour under different physical conditions.

In 1926, Erwin Schrödinger developed the wave-mechanical formulation of quantum mechanics and introduced the equation that now bears his name. The Schrödinger equation became one of the fundamental equations of non-relativistic quantum mechanics.

It provides a mathematical description of quantum systems, allowing us to determine their wavefunctions, possible energy states and time evolution.

In this section, we introduce both the time-independent and time-dependent forms of the Schrödinger equation and discuss their significance in understanding quantum tunnelling.

### 3.2 Time-Independent Schrödinger Equation

The time-independent Schrödinger equation describes the spatial behaviour of a quantum system when its Hamiltonian does not explicitly depend on time.

For a particle of mass $m$ moving in one dimension under a potential energy function $V(x)$, the equation is

$$
\boxed{ -\frac{\hbar^2}{2m} \frac{d^2\psi(x)}{dx^2} + V(x)\psi(x) = E\psi(x) }
$$

where:

- $\hbar$ is the reduced Planck constant, defined as $\hbar = \frac{h}{2\pi}$
- $m$ is the mass of the particle.
- $\psi(x)$ is the spatial wavefunction.
- $V(x)$ represents the potential energy as a function of position.
- $E$ represents the energy eigenvalue of the quantum state.

The equation can also be expressed using the Hamiltonian operator:

$$
\boxed{\hat{H}\psi(x)=E\psi(x)}
$$

where the Hamiltonian operator for a one-dimensional particle is

$$
\hat{H}= -\frac{\hbar^2}{2m} \frac{d^2}{dx^2}+V(x)
$$

The Hamiltonian represents the total energy operator of the system, consisting of kinetic and potential energy contributions.

### 3.3 Physical Interpretation of the Time-Independent Equation

The time-independent Schrödinger equation is an energy eigenvalue equation. It describes the allowed stationary states of a quantum system and their corresponding energy eigenvalues.

Its physical significance can be understood through the following points:

**1. Wavefunction and Quantum State**

The spatial wavefunction $\psi(x)$ describes the quantum state of the particle in position space. Unlike a classical trajectory, it does not specify a definite position of the particle.

**2. Probability Density**

According to the Born interpretation, the squared magnitude of the wavefunction gives the probability density of finding the particle at a particular position:

$$
\boxed{P(x)=|\psi(x)|^2}
$$

The probability of finding the particle between positions $x_1$ and $x_2$ is therefore

$$
P(x_1\leq x\leq x_2) = \int_{x_1}^{x_2}|\psi(x)|^2\,dx
$$

For a normalized wavefunction,

$$
\boxed{ \int_{-\infty}^{\infty}|\psi(x)|^2\,dx=1 }
$$

**3. Allowed Energy States**

Solving the time-independent Schrödinger equation under appropriate boundary conditions determines the allowed energy eigenvalues and their corresponding wavefunctions.

For confined systems, such as a particle in a potential well, the allowed energies are generally discrete. For other systems, such as a free particle, the energy spectrum can be continuous.

Thus, the equation provides a way to understand the spatial behaviour and energy structure of quantum systems.

### 3.4 Time-Dependent Schrödinger Equation

While the time-independent equation describes stationary states and their spatial wavefunctions, quantum systems can also undergo changes with time.

The time-dependent Schrödinger equation describes how the quantum state evolves with time.

For a particle of mass $m$ moving in one dimension, its general form is

$$
\boxed{ i\hbar\frac{\partial\Psi(x,t)}{\partial t} = \left[ -\frac{\hbar^2}{2m} \frac{\partial^2}{\partial x^2} + V(x,t) \right]\Psi(x,t) }
$$

where:

- $i$ is the imaginary unit.
- $\hbar$ is the reduced Planck constant.
- $\Psi(x,t)$ is the time-dependent wavefunction.
- $m$ is the mass of the particle.
- $V(x,t)$ is the potential energy, which may depend on both position and time.

The equation can also be written in its general operator form:

$$
\boxed{ i\hbar\frac{\partial}{\partial t} \Psi(x,t)=\hat{H}\Psi(x,t) }
$$

Here, $\hat{H}$ is the Hamiltonian operator representing the total energy of the system.

The time-dependent wavefunction contains information about the quantum state as it evolves. Its squared magnitude gives the probability density of finding the particle at position $x$ and time $t$:

$$
\boxed{P(x,t)=|\Psi(x,t)|^2}
$$

For a normalized state,

$$
\int_{-\infty}^{\infty}|\Psi(x,t)|^2\,dx=1
$$

Therefore, the time-dependent Schrödinger equation provides the mathematical framework for describing the evolution of quantum systems.

### 3.5 Relationship Between the Time-Independent and Time-Dependent Equations

The time-independent and time-dependent Schrödinger equations are closely related.

The time-dependent Schrödinger equation is the general equation governing the evolution of a quantum state. When the potential energy does not explicitly depend on time, the Hamiltonian is time-independent, and the equation can be solved using separation of variables.

In this case, the wavefunction can be expressed as

$$
\Psi(x,t)=\psi(x)T(t)
$$

where $\psi(x)$ represents the spatial part and $T(t)$ represents the temporal part.

For an energy eigenstate, the resulting time-dependent wavefunction takes the form

$$
\boxed{ \Psi(x,t)=\psi(x)e^{-iEt/\hbar} }
$$

Here, $\psi(x)$ satisfies the time-independent Schrödinger equation, while the exponential term describes its time evolution.

This relationship shows that the time-independent equation can be obtained as the spatial eigenvalue equation associated with the time-dependent Schrödinger equation for a time-independent Hamiltonian.

It is important to note that this separation applies to stationary energy eigenstates. A general quantum state can be a superposition of multiple energy eigenstates, each with its own time-dependent phase.

### 3.6 Relevance to Quantum Tunnelling

The Schrödinger equation provides the mathematical framework required to understand quantum tunnelling. It allows us to investigate how the wavefunction of a particle behaves when it encounters different potential energy configurations.

Two important situations relevant to our investigation are potential barriers and potential wells.

**1. Particle Encountering a Potential Barrier**

Consider a particle approaching a potential barrier with energy $E$, where the barrier height is $V_0$, such that

$$
E<V_0
$$

According to classical mechanics, the particle cannot cross the barrier because it does not possess sufficient energy to overcome it.

However, quantum mechanics predicts a different behaviour. When the Schrödinger equation is solved for this potential configuration, the wavefunction penetrates into the classically forbidden region.

For a finite-width barrier, the wavefunction can extend beyond the barrier, resulting in a non-zero probability of detecting the particle on the other side.

This phenomenon is known as **quantum tunnelling**.

<!-- TODO: add figure "Quantum tunnelling through a rectangular potential barrier":
![Quantum tunnelling through a rectangular potential barrier](path/to/image.png) -->

**2. Particle Confined Within a Potential Well**

A potential well provides another important application of the Schrödinger equation.

When a particle is confined within a potential well, solving the equation under appropriate boundary conditions determines its allowed energy states and corresponding wavefunctions.

<!-- TODO: add figure "Quantum particle confined in a potential well":
![Quantum particle confined in a potential well](path/to/image.png) -->

These confined states are particularly important in semiconductor heterostructures, where thin semiconductor layers can create quantum wells.

In a double-barrier structure, a quantum well is formed between two potential barriers. The allowed states within this well can interact with incoming electrons, leading to resonant transmission under suitable energy conditions.

This forms the physical basis for understanding resonant tunnelling devices, which are the primary focus of the present investigation.

**Connection to the Present Project**

In this project, the Schrödinger equation will serve as the starting point for investigating electron transport through nanoscale semiconductor structures.

We will use it to study wavefunction behaviour in different potential configurations, calculate transmission probabilities and eventually understand resonant tunnelling through semiconductor double-barrier structures.

The mathematical treatment of these systems, including the detailed derivations and solutions, is presented separately in `mathematical_derivations.md`.
## 4. Time-Independent Schrödinger Equation

## 5. Potential Barriers and Potential Wells

## 6. Reflection and Transmission

## 7. Quantum Transport

## 8. Landauer Formalism

## 9. Semiconductor Heterostructures

## 10. Resonant Tunnelling

## 11. Resonant Tunnelling Diodes
