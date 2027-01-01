# A simultaneous Gram bound for every string

## Exact effects from unambiguous strings

Average the measurement over simultaneous rotations and permutations of the data sites, relabeling strings under permutation. The program and a basis string x at the identity rotation have total magnetic number h, the number of zeros minus m/2. An invariant effect acts as identity on each spin-J representation tensored with a positive multiplicity effect. In sector J the input is a spin vector of magnetic number h times a multiplicity vector vₓ. When the magnitude of h exceeds J the vector vanishes. An incorrect string outcome has probability zero separately in every sector, by positivity.

For a family of vectors vₓ the matrix G of their inner products determines feasibility of individual unambiguous probabilities dₓ. Exactly the following is required:

```math
G\succeq\mathrm{diag}(d_x).
```

Necessity follows by contracting the vectors through the square roots of the successful effects into a direct sum of mutually orthogonal output spaces. Conversely send vₓ to √dₓ times its orthogonal label. The inequality makes this a well-defined contraction even with linear dependencies. Extend it by zero on the orthogonal complement and add failure. The zero-error condition on basis strings forces each induced positive data effect to have support only on its desired ray. No off-diagonal ambiguity remains on superpositions.

Permutation symmetry makes dₓ a number d(J,h) common to all strings of weight h. Set d(J,h)=0 for absent weights. A common success p is possible when every weight's sum over J is at least p, since thinning can be done after obtaining the label.

## Change of coupling order

Write s=m/2 for maximal data spin. Decompose the data into spins j=s,s−1,… down to zero or one half, and multiplicity labels. Changing from strings to this basis acts within each magnetic number, so the success diagonal is unchanged. Each program bundle has spin n/2, at opposite extreme magnetic numbers. Their product has spin ℓ from 0 to n with magnetic number zero and squared coefficient

```math
|c_\ell|^2=(2\ell+1)a_\ell,\qquad
a_\ell=\frac{(n!)^2}{(n-\ell)!(n+\ell+1)!}.
```

This follows from the extremal Clebsch–Gordan coefficient, whose factorial sum has one term. Extend a by zero above n. The projected vectors for distinct j or data multiplicity occupy orthogonal multiplicity spaces. In one such block the column of weight h has entries cℓ times the coefficient coupling (ℓ,0) and (j,h) to (J,h). By the permutation and sign symmetries of the 3j symbol,

```math
C_{\ell 0,jh}^{Jh}=(-1)^{\ell+h-J}
\sqrt{\frac{2J+1}{2\ell+1}}\ C_{Jh,j(-h)}^{\ell 0}.
```

The signs factor into row and column signs, harmless for a diagonal constraint. The last coefficients form a real orthogonal change of basis on the zero magnetic subspace of spins J and j. The h index runs from −min(J,j) to min(J,j) in unit steps. The eigenvalue label ℓ runs from the absolute difference of J,j through J+j, including any zero program coefficients.

Thus after a diagonal rephasing the Gram block G(J,j) is a function of the squared total spin A on that subspace. Its eigenvalues at A=ℓ(ℓ+1) are (2J+1)aℓ. Spin ladder operators give its real symmetric tridiagonal representation

```math
\begin{aligned}
A_{h,h}&=J(J+1)+j(j+1)-2h^2,\\
A_{h,h+1}&=\sqrt{(J-h)(J+h+1)(j-h)(j+h+1)}.
\end{aligned}
```

The constraints G(J,j) ≥ diag d(J,h) in positive matrix order are required for every j. In particular **sectors J smaller than s cannot simply be removed**. They still carry feasible outcomes of smaller absolute magnetic number.

## Local approximation at the square-root scale

Fix a finite cutoff R, and write y=J/√n, z=j/√n, x=h/√n, cₙ=s/√n. Throughout J≤R√n the largest ℓ is O(√n), so all eigenvalues are positive for large n. Define B=(n+1)G(J,j)/(2J+1). The factorial formula gives

```math
(n+1)a_\ell=\prod_{r=1}^\ell\frac{n+1-r}{n+1+r}
=\exp[-\ell(\ell+1)/n+o(1)]
```

uniformly here. Hence B differs from exp(−A/n) by o(1) in spectral norm. We also need absolute row sums of its inverse. In the maximum absolute row-sum norm,

```math
B^{-1}=\prod_{r=n+1}^\infty\left(I-\frac{A}{r(r+1)}\right)^{-1}
=\exp(A/n)+o(1).
```

The first identity telescopes on each eigenvalue. For the second, A has row norm O(n), the first-order logarithm sums to A/(n+1), and the higher terms have total norm O(n² times the sum of r⁻⁴ for r>n), hence O(1/n). The inverse has nonnegative entries by the convergent geometric series for each factor.

The row sum of A/n at h equals

```math
f(y,z,x)=\left(\sqrt{y^2-x^2}+\sqrt{z^2-x^2}\right)^2
```

up to o(1) uniformly. At an endpoint a missing off-diagonal term has limiting value zero. For a fixed power k, the row sum of (A/n)ᵏ differs from fᵏ by o(1), since the tridiagonal walk moves at most k lattice steps and f is uniformly continuous on the compact domain. More explicitly, multiply the vector of the preceding power's row sums by A/n and use the bounded row norm and the vanishing variation of f on neighboring indices. The uniform exponential tail bound then gives row sum exp(f)+o(1) for B inverse.

## An attaining finite rule

For J≤R√n and J+s≤n form the inverse Gram matrices. At each weight take the minimum over j containing that weight of the reciprocal absolute row sum of G(J,j) inverse. Set all other d(J,h) to zero. This includes the full positive low-spin blocks. The rule is feasible because an inverse matrix is bounded above by the diagonal of its absolute row sums, by the inequality twice the product of two absolute values is at most the sum of their squares. Inverting gives exactly the required lower diagonal bound on G.

Since f increases in z, the common feasible rates on active weights equal

```math
d(J,h)=\frac{2J+1}{n+1}
\left[\exp\{-f(y,c_n,x)\}+o(1)\right]
```

uniformly for fixed R greater than the limiting c. For any sequence of weights with h/√n tending to x, summing from J equal to the absolute weight to R√n gives a Riemann integral. Substituting u=√(y²−x²), that integral becomes

```math
\int_0^{\sqrt{R^2-x^2}}\!2u\,
\exp\left[-\left(u+\sqrt{c^2-x^2}\right)^2\right]du .
```

Let R increase after taking the large n limit. The omitted tail is uniformly bounded by exp(−R²+c²), and the minimum of the infinite integrals occurs at x=0. Compactness of the normalized weights allows selecting a convergent subsequence of worst weights, so this bound is uniform. A finite implementation can also include every invertible sector up to J+s=n, which dominates each fixed cutoff.

## A matching witness

Use the j=s constraint alone. Take a unit vector uniform on the allowed magnetic numbers with absolute value at most n^(1/4), in the rephased coordinates. This set grows and occupies a vanishing fraction of √n. Restrict it without renormalization to the active coordinates for each J. Summing the diagonal quadratic forms over J bounds p from above by the summed Gram quadratic forms, since the full weights sum to one.

For δ√n≤J≤R√n with fixed 0<δ<R, the entire vector is active eventually. Away from its two boundary rows A/n sends this vector to (y+cₙ)² times itself up to a vanishing norm error, by the row sum estimate. The finitely many rows touching the boundary contribute vanishing norm because the vector has growing support and the operator rows are bounded. The spectral theorem, the Lipschitz property of the decreasing exponential on the nonnegative axis and the approximation for B give a B quadratic form of exp(−(y+cₙ)²)+o(1). Thus the central range contributes the stated integral restricted to [δ,R].

Below δ√n, bound each term by (2J+1)/(n+1), costing at most δ²+o(1). Above R√n with R>c, the norm is at most (2J+1)a at index J−s. The product formula bounds that a by exp(−(J−s)(J−s+1)/(n+1))/(n+1), including zero coefficients. Its summed tail tends uniformly to zero as R grows. Sending δ down to zero and R to infinity proves the converse and completes the limit.

[Model and theorem](README.md) · [Verification](../verification/README.md)
