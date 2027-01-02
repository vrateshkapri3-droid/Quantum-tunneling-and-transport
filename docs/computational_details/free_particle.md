# Free Particle: Mathematical Derivation

## 1. Governing Equation

For a free particle, the potential energy is zero:

\[
V(x)=0
\]

The one-dimensional time-independent Schrödinger equation is

\[
-\frac{\hbar^2}{2m}\frac{d^2\psi(x)}{dx^2}
+V(x)\psi(x)=E\psi(x)
\]

Substituting \(V(x)=0\),

\[
-\frac{\hbar^2}{2m}\frac{d^2\psi(x)}{dx^2}
=E\psi(x)
\]

Rearranging,

\[
\frac{d^2\psi(x)}{dx^2}
+\frac{2mE}{\hbar^2}\psi(x)=0
\]

Defining the wave number as

\[
k^2=\frac{2mE}{\hbar^2}
\]

we obtain

\[
\boxed{
\frac{d^2\psi(x)}{dx^2}+k^2\psi(x)=0
}
\]

## 2. Solution of the Differential Equation

Assume a trial solution of the form

\[
\psi(x)=Ae^{rx}
\]

Its second derivative is

\[
\frac{d^2\psi(x)}{dx^2}=Ar^2e^{rx}
\]

Substituting into the governing equation,

\[
Ar^2e^{rx}+k^2Ae^{rx}=0
\]

Therefore, the characteristic equation is

\[
r^2+k^2=0
\]

Solving,

\[
r=\pm ik
\]

Hence, the general solution is

\[
\boxed{
\psi(x)=Ae^{ikx}+Be^{-ikx}
}
\]

For our computational demonstration, we consider only the wave travelling in the positive \(x\)-direction. Thus, setting \(B=0\),

\[
\boxed{\psi(x)=Ae^{ikx}}
\]

## 3. Normalisation

For the computational demonstration, we consider a finite spatial interval of length \(L\), from \(-L/2\) to \(L/2\).

The normalisation condition is

\[
\int_{-L/2}^{L/2}|\psi(x)|^2\,dx=1
\]

Substituting the plane-wave solution,

\[
|A|^2\int_{-L/2}^{L/2}|e^{ikx}|^2\,dx=1
\]

Since \(k\) and \(x\) are real,

\[
|e^{ikx}|^2=1
\]

Therefore,

\[
|A|^2L=1
\]

Choosing a real positive amplitude,

\[
\boxed{A=\frac{1}{\sqrt{L}}}
\]

The normalised illustrative wavefunction is consequently

\[
\boxed{
\psi(x)=\frac{1}{\sqrt{L}}e^{ikx}
}
\]

## 4. Energy and Wavelength

From the definition of the wave number,

\[
k^2=\frac{2mE}{\hbar^2}
\]

the kinetic energy is

\[
\boxed{E=\frac{\hbar^2k^2}{2m}}
\]

The corresponding de Broglie wavelength is

\[
\boxed{\lambda=\frac{2\pi}{k}}
\]

In our Python implementation, we select an illustrative wave number:

\[
k=1\,\mathrm{nm}^{-1}
\]

Therefore,

\[
\lambda=2\pi\,\mathrm{nm}
\approx 6.283\,\mathrm{nm}
\]

The wave number is an adjustable parameter, not a fixed physical constant.

## 5. Expressions Used in the Python Code

The mathematical results correspond directly to the following implementation:

| Mathematical expression | Python code |
|---|---|
| \(k=1\,\mathrm{nm}^{-1}\) | `k_nm = 1.0` |
| \(\psi(x)=Ae^{ikx}\) | `psi = (1/np.sqrt(L)) * np.exp(1j*k_nm*x)` |
| \(A=1/\sqrt{L}\) | `1 / np.sqrt(L)` |
| \(P(x)=|\psi(x)|^2\) | `probability_density = np.abs(psi)**2` |
| \(E=\hbar^2k^2/(2m)\) | `E = (hbar**2 * k**2)/(2*m_e)` |

**Note:** The spatial coordinate and wave number in the Python implementation are expressed in nm and nm\(^{-1}\), respectively, so their product \(kx\) is dimensionless. The finite-interval normalisation is an illustrative convention; it does not impose hard-wall boundary conditions on the free particle.