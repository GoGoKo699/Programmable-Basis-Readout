# Reading map

[Worked tutorial](tutorial.md) · [Scientific statement](../science/README.md)

## Source bridge

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 prepublication draft. Sections 2.3.1 and 3.1.2 treat measurement effects and ensemble discrimination. Our finite optimization replaces an ordinary error score by orthogonal conclusive labels plus one failure effect. Section 1.1.3 supplies operator norms. The angular-momentum identities are linked separately in the bibliography, and the tridiagonal estimates are derived in the proof.

The first 12 steps connect the physical inputs with the mathematical question. The remaining 18 follow the proof from its local mechanism to the complete operational claim. Read each stage in order. Each row builds on the preceding step unless another dependency is named.

## Background

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M01 | What specifies a measurement basis? | Keep the two labeled rays while eliminating global phases. | [Model](../science/README.md) |
| M02 | What does the program supply? | Count n copies of each orthogonal ray. | [Model](../science/README.md) |
| M03 | How are arbitrary data tested? | View outputs as effects on all m data qubits. | [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M04 | Why require a common probability? | Exclude input-dependent renormalization on success. | [Model](../science/README.md) |
| M05 | What is destructive readout? | Track the classical label and any external reference. | [Model](../science/README.md) |
| M06 | How can an early record fail? | Use positivity of effects on a continuously varying ray. | [Model](../science/README.md) |
| M07 | What does a rotation average do? | Equalize the basis-dependent score. | [Model](../science/README.md) |
| M08 | What does a site permutation preserve? | Identify equivalent strings by magnetic number. | [Exact effects](../science/spin-sectors.md) |
| M09 | Where is the orientation information? | Separate spin representations from multiplicities. | [Coupling](../science/spin-sectors.md) |
| M10 | Why anticorrelate the bundles? | Give the program zero total magnetic number. | [Coupling](../science/spin-sectors.md) |
| M11 | What is a Gram matrix? | Encode all column overlaps as an operator. | [§1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M12 | How does abstention alter discrimination? | Allow the leftover effect to report failure. | [§3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |

## Research argument

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M13 | Why demand orthogonal conclusive vectors? | Implement an error-free decision by contraction. | [Exact effects](../science/spin-sectors.md) |
| M14 | Why do basis checks suffice? | Use positive effects to determine their full support. | [Exact effects](../science/spin-sectors.md) |
| M15 | What varies sector by sector? | Permit different rates for one string in different spins. | [Exact effects](../science/spin-sectors.md) |
| M16 | How does a string become a spin superposition? | Change coordinates within each magnetic weight. | [Coupling](../science/spin-sectors.md) |
| M17 | Where do the factorials enter? | Expand the two extreme program weights into total spin. | [Coupling](../science/spin-sectors.md) |
| M18 | How does exchanging coupling order help? | Extract an orthogonal matrix and diagonal eigenvalues. | [Coupling](../science/spin-sectors.md) |
| M19 | Which weights are absent? | Retain smaller weights even for total spin below data spin. | [Coupling](../science/spin-sectors.md) |
| M20 | How are adjacent weights related? | Write the total-spin Casimir using raising and lowering. | [Coupling](../science/spin-sectors.md) |
| M21 | Why scale by the square root? | Read the Gaussian profile from the product formula. | [Local approximation](../science/spin-sectors.md) |
| M22 | Why use two different norms? | Separate quadratic-form control from inverse row control. | [Local approximation](../science/spin-sectors.md) |
| M23 | How do finite walks become local? | Control the variation of row sums over bounded steps. | [Local approximation](../science/spin-sectors.md) |
| M24 | How are rates constructed? | Invert a diagonal majorant of the inverse Gram matrix. | [Finite rule](../science/spin-sectors.md) |
| M25 | Why take a minimum over data spins? | Retain one feasible rate for every label multiplicity. | [Finite rule](../science/spin-sectors.md) |
| M26 | What sets the worst weight? | Transform the integral to isolate the transverse component. | [Finite rule](../science/spin-sectors.md) |
| M27 | What does a central wave packet test? | Use a common dual vector across spin sectors. | [Witness](../science/spin-sectors.md) |
| M28 | Why are the edges harmless? | Bound the small-spin mass and the large-spin Gaussian tail. | [Witness](../science/spin-sectors.md) |
| M29 | What is the critical curve? | Match the witness integral with the receiver's worst weight. | [Model](../science/README.md) |
| M30 | How do other batch scales follow? | Use dummy inputs and monotonicity of exact retrieval. | [Model](../science/README.md) |
