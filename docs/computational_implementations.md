# Computational Implementations

## 1. Introduction
### Purpose of Computational Modelling

The primary purpose of computational modelling in this project is to investigate quantum mechanical phenomena governing electron transport in nanoscale semiconductor structures. At these length scales, classical descriptions of electron motion are often insufficient, and quantum mechanical effects such as wave-like behaviour, tunnelling, and resonant transmission become increasingly important.

Analytical solutions of the Schrödinger equation provide valuable physical insight; however, obtaining exact solutions becomes increasingly difficult for complex potential configurations and realistic device structures. Computational methods provide a systematic approach to studying these systems by translating the governing quantum mechanical equations into mathematical models that can be evaluated using numerical techniques.

In this project, Python is used as the primary computational tool to construct and investigate different potential energy configurations. Beginning with a free particle as a reference system, the study progressively considers potential wells, potential barriers, quantum tunnelling, and double-barrier structures associated with resonant tunnelling.

The computational approach aims to:

- Visualise the spatial behaviour of quantum mechanical wavefunctions and their probability densities.
- Investigate how different potential energy profiles influence electron behaviour.
- Examine the dependence of tunnelling and transmission on particle energy, barrier height, and barrier width.
- Understand resonant transmission through double-barrier structures.
- Compare computational results with analytical predictions and established physical principles wherever possible.

Ultimately, computational modelling serves as a bridge between the theoretical foundations of quantum mechanics and the physical understanding of nanoscale semiconductor transport. It also provides a foundation for extending the investigation towards more complex quantum device structures.

### Role of Numerical Simulations in This Investigation

Numerical simulations play an important role in investigating quantum mechanical systems whose behaviour cannot always be described conveniently through analytical solutions. By solving the governing equations computationally, it becomes possible to examine how changes in physical parameters influence the behaviour of quantum particles.

In this investigation, numerical simulations will primarily be used to study the behaviour of electrons in different one-dimensional potential energy configurations. The time-independent Schrödinger equation provides the theoretical foundation for calculating the allowed energy states and corresponding wavefunctions. Numerical techniques, particularly finite-difference discretisation and matrix-based methods, can be employed to solve the equation for potential profiles where analytical solutions are difficult to obtain.

The simulations will be developed progressively, beginning with simple systems and advancing towards more complex structures. Particular attention will be given to:

- **Wavefunction behaviour:** Examining how the wavefunction varies spatially under different potential energy configurations.
- **Potential-dependent effects:** Investigating how changing the shape, height, and width of a potential influences electron behaviour.
- **Quantum tunnelling:** Studying the penetration of an electron wavefunction into classically forbidden regions and the resulting transmission through potential barriers.
- **Transmission characteristics:** Analysing how the transmission probability varies with the incident electron energy and barrier parameters.
- **Resonant tunnelling:** Investigating transmission through double-barrier structures and identifying resonant conditions associated with enhanced transmission.

Python libraries such as NumPy, SciPy, and Matplotlib will be used for numerical calculations, scientific computation, and graphical visualisation, respectively.

The resulting numerical data and plots will help establish relationships between the physical parameters of a quantum system and its transport characteristics. Wherever possible, the numerical results will be compared with analytical solutions and established theoretical predictions to assess their accuracy and physical consistency.

Through this progressive approach, numerical simulations will provide a practical means of exploring quantum transport phenomena and understanding the underlying physics of nanoscale semiconductor structures.

### Python Libraries and Computational Tools

Python is selected as the primary programming language for this investigation because of its extensive scientific computing ecosystem, numerical capabilities, and flexibility in implementing mathematical models of quantum mechanical systems.

Several scientific Python libraries and computational tools will be used to perform numerical calculations, solve differential equations, manipulate mathematical data, and visualise the resulting physical quantities.

#### 1. NumPy

[NumPy – Official Website](https://numpy.org/) | [Documentation](https://numpy.org/doc/stable/)

NumPy is used for numerical computation and efficient manipulation of multidimensional arrays.

In this project, it will primarily be used for:

- Defining spatial coordinates and discretising the computational domain.
- Performing mathematical operations involving wavefunctions and potential energy profiles.
- Calculating complex-valued wavefunctions and probability densities.
- Performing array-based numerical calculations efficiently.

#### 2. SciPy

[SciPy – Official Website](https://scipy.org/) | [Documentation](https://docs.scipy.org/doc/scipy/)

SciPy provides scientific and numerical algorithms built on top of NumPy.

It will be used for more advanced computational tasks, including:

- Solving eigenvalue problems associated with discretised Hamiltonian matrices.
- Numerical integration and differential equation solving.
- Matrix operations and numerical linear algebra.
- Calculating time evolution of quantum states using appropriate numerical methods.

In particular, eigenvalue solvers such as `scipy.linalg.eigh` will be useful for obtaining the energy eigenvalues and eigenstates of discretised quantum systems.

#### 3. Matplotlib

[Matplotlib – Official Website](https://matplotlib.org/) | [Documentation](https://matplotlib.org/stable/)

Matplotlib is used for graphical visualisation of computational results.

It will help in:

- Plotting real and imaginary components of wavefunctions.
- Visualising probability densities.
- Representing different potential energy configurations.
- Studying transmission and reflection characteristics.
- Comparing numerical results for different physical parameters.

#### 4. Jupyter Notebook

[Jupyter – Official Website](https://jupyter.org/) | [Documentation](https://docs.jupyter.org/)

Jupyter Notebook may be used for interactive computational experiments, testing numerical methods, and analysing intermediate results.

It provides an environment in which mathematical expressions, Python code, explanatory text, and graphical outputs can be combined.

#### 5. Visual Studio Code

[Visual Studio Code – Official Website](https://code.visualstudio.com/) | [Documentation](https://code.visualstudio.com/docs)

Visual Studio Code is used as the primary development environment for writing, organising, debugging, and executing Python programs.

The source code for the computational models is maintained separately in the `src/` directory to keep the project organised and reproducible.

#### 6. Git and GitHub

[Git – Official Website](https://git-scm.com/) | [Documentation](https://git-scm.com/doc)

[GitHub – Official Website](https://github.com/) | [Documentation](https://docs.github.com/)

Git and GitHub are used for version control, project organisation, and documentation.

They provide a means of tracking modifications to the source code, maintaining research documentation, and sharing the computational investigation in a reproducible format.

#### Summary

| Library / Tool | Primary purpose |
|---|---|
| [NumPy](https://numpy.org/) | Numerical calculations and array operations |
| [SciPy](https://scipy.org/) | Numerical solvers and linear algebra |
| [Matplotlib](https://matplotlib.org/) | Graphical visualisation |
| [Jupyter Notebook](https://jupyter.org/) | Interactive computational experiments |
| [Visual Studio Code](https://code.visualstudio.com/) | Python development and debugging |
| [Git](https://git-scm.com/) and [GitHub](https://github.com/) | Version control and project documentation |

These tools together provide the computational environment required to implement, analyse, and document the quantum mechanical models developed throughout this project.

## 2. Numerical Methods

### 2.1 Spatial Discretisation
#### 2.1.1 Finite Difference Method
#### 2.1.2 Finite Element Method
#### 2.1.3 Spectral Methods

### 2.2 Numerical Solution of the Schrödinger Equation
#### 2.2.1 Hamiltonian Matrix Construction
#### 2.2.2 Matrix Diagonalisation
#### 2.2.3 Shooting and Numerov Methods

### 2.3 Numerical Methods for Quantum Transport
#### 2.3.1 Transfer Matrix Method
#### 2.3.2 Scattering Matrix Method
#### 2.3.3 Non-Equilibrium Green's Function Method

### 2.4 Time-Dependent Quantum Simulations
#### 2.4.1 Matrix Exponential Method
#### 2.4.2 Crank–Nicolson Method
#### 2.4.3 Split-Operator Method

### 2.5 Boundary Conditions and Numerical Accuracy
#### 2.5.1 Boundary Conditions
#### 2.5.2 Grid Convergence
#### 2.5.3 Numerical Stability and Error Analysis

## 3. Potential Energy Configurations
### 3.1 Free Particle

#### 1. Governing Schrödinger Equation

For a free particle, the potential energy is zero:

$$
V(x)=0
$$

The one-dimensional time-independent Schrödinger equation is

$$
-\frac{\hbar^2}{2m}\frac{d^2\psi(x)}{dx^2}
+V(x)\psi(x)=E\psi(x)
$$

Substituting $V(x)=0$:

$$
-\frac{\hbar^2}{2m}\frac{d^2\psi(x)}{dx^2}
=E\psi(x)
$$

Rearranging,

$$
\frac{d^2\psi(x)}{dx^2}
+\frac{2mE}{\hbar^2}\psi(x)=0
$$

Define the wave number $k$ as

$$
k^2=\frac{2mE}{\hbar^2}
$$

Therefore,

$$
\boxed{\frac{d^2\psi(x)}{dx^2}+k^2\psi(x)=0}
$$

This is the differential equation solved analytically in our free-particle implementation.

#### 2. Analytical Solution

Assume a solution of the form

$$
\psi(x)=Ae^{rx}
$$

Differentiating twice,

$$
\frac{d^2\psi(x)}{dx^2}=r^2Ae^{rx}
$$

Substituting into the differential equation:

$$
r^2Ae^{rx}+k^2Ae^{rx}=0
$$

For a non-zero solution,

$$
r^2+k^2=0
$$

Hence,

$$
r=\pm ik
$$

The general solution is

$$
\psi(x)=Ae^{ikx}+Be^{-ikx}
$$

For a particle travelling in the positive $x$-direction, we consider only the right-moving wave by setting $B=0$:

$$
\boxed{\psi(x)=Ae^{ikx}}
$$

#### 3. Normalisation

For an illustrative finite interval of length $L$, we choose the normalisation convention

$$
\int_{-L/2}^{L/2}|\psi(x)|^2\,dx=1
$$

Since

$$
|\psi(x)|^2=|A|^2
$$

we obtain

$$
|A|^2\int_{-L/2}^{L/2}dx=1
$$

Therefore,

$$
|A|^2L=1
$$

Choosing a real positive amplitude,

$$
\boxed{A=\frac{1}{\sqrt{L}}}
$$

The resulting wavefunction is

$$
\boxed{\psi(x)=\frac{1}{\sqrt{L}}e^{ikx}}
$$

**Note:** This finite-interval normalisation is an illustrative convention. It does not impose hard-wall boundary conditions. An ideal free-particle plane wave is not square-integrable over the entire infinite domain.

#### 4. Energy and Wavelength

From the definition of the wave number,

$$
k^2=\frac{2mE}{\hbar^2}
$$

The energy is

$$
\boxed{E=\frac{\hbar^2k^2}{2m}}
$$

The de Broglie wavelength is related to the wave number by

$$
\boxed{\lambda=\frac{2\pi}{k}}
$$

In the implementation, we choose

$$
k=1\ \text{nm}^{-1}
$$

This gives

$$
\lambda=2\pi\ \text{nm}\approx 6.283\ \text{nm}
$$

The energy depends quadratically on the wave number:

$$
E\propto k^2
$$

#### 5. Connection with Python Implementation

The following table connects the mathematical expressions with their corresponding computational operations.

| Mathematical expression | Python implementation |
|---|---|
| $k=1\ \text{nm}^{-1}$ | `k_nm = 1.0` |
| $k$ in SI units | `k = k_nm * 1e9` |
| $E=\frac{\hbar^2k^2}{2m}$ | `E = hbar**2 * k**2 / (2*m_e)` |
| $\psi(x)=\frac{1}{\sqrt L}e^{ikx}$ | `psi = (1/np.sqrt(L))*np.exp(1j*k_nm*x)` |
| $|\psi(x)|^2$ | `probability_density = np.abs(psi)**2` |

The real and imaginary components of the wavefunction are plotted separately to illustrate its complex oscillatory behaviour. The probability density remains constant because

$$
\boxed{|\psi(x)|^2=\frac{1}{L}}
$$

This is the expected result for a plane wave: the probability density is uniform across the chosen interval.

#### Expected Computational Output

The following figure illustrates the output generated by executing
the free-particle Python program.

![Free Particle](../results_figure_from_code/free_particle.png)

**Figure:** Real and imaginary components of the free-particle wavefunction and its probability density.

### 3.2 Infinite Potential Well
### 3.3 Finite Potential Well
### 3.4 Rectangular Potential Barrier

## 4. Quantum Tunnelling Simulations
### 4.1 Wavefunction Inside a Potential Barrier
### 4.2 Reflection and Transmission
### 4.3 Transmission Probability
### 4.4 Dependence on Barrier Width and Height

## 5. Resonant Tunnelling Simulations
### 5.1 Double-Barrier Potential
### 5.2 Formation of Quasibound States
### 5.3 Resonant Transmission
### 5.4 Transmission Spectrum

## 6. Computational Results and Analysis
- Numerical results.
- Graphs and visualisations.
- Comparison with analytical results.
- Numerical limitations and errors.

## 7. Future Computational Extensions
- Different barrier configurations.
- Parameter optimisation.
- Extensions to more complex semiconductor structures.
