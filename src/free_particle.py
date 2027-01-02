import numpy as np
import matplotlib.pyplot as plt

hbar= 1.054e-34 # value of reduced Plank's constant in J.s
mass=9.1e-31 # considered as mass of electron kgs
# V(x)=0  free particle will have no potential energy
e= 1.67e-19 #charge 

# Defining the region

L = 50.0  # lenght in nanometers
x=np.linspace(-L/2,L/2,2000) 
x_m= x*10-9  # length in meters

# Define particle properties

k_nm=1.0  # wave number (nm^-1)
k =k_nm*1e9 # wave number (m^-1)

# Energy calculation

E= (hbar**2*k**2)/(2*mass)
E_eV=E/e

# Wavefunction calculation

psi= (1/np.sqrt(L))*np.exp(1j*k_nm*x) # Normalized psi

prob=np.abs(psi)**2

# Ploting wavefunction and probability density

fig, axes= plt.subplots(2,1, figsize=(9,7))

# real and imaginary parts
axes[0].plot(x,np.real(psi), label="Real part")
axes[0].plot(x,np.imag(psi), label="Imaginary part")
axes[0].set_title("Free particle solution")
axes[0].set_xlabel("Position(nm)")
axes[0].set_ylabel(r"$\psi(x)$ (nm$^{-1/2}$)")
axes[0].legend()
axes[0].grid(True)

# Probability density
axes[1].plot(x, prob)

axes[1].set_title("Probability Density")
axes[1].set_xlabel("Position (nm)")
axes[1].set_ylabel(r"$|\psi(x)|^2$ (nm$^{-1}$)")
axes[1].grid(True)

plt.tight_layout()
plt.show()

""" The obtained figure can be seen in /computational_implementations.md """