# Exact batch readout from an antiparallel spin program

## Task and limit

An arbitrary common rotation U in SU(2) defines the two basis rays U|0⟩ and U|1⟩. Supply n copies of each, labeled by ray. All m later qubits and all training states are jointly available for one unrestricted measurement. On success require the ideal classical product measurement on the data with an input-independent probability p. In the reference basis every string x therefore induces the data effect p|x⟩⟨x|. In the rotated basis conjugate by the m-fold tensor power of U. These effects specify the destructive measurement even with an external reference. The failure effect fills the remainder.

For the maximum worst-basis probability, when n tends to infinity and m/(2√n) tends to a fixed positive c,

```math
p_\star\longrightarrow \int_0^\infty 2y\,e^{-(y+c)^2}\,dy
=e^{-c^2}-\sqrt{\pi}\,c\,\mathrm{erfc}(c).
```

A common random rotation symmetrizes any basis-dependent success probability to at least its worst value. Conditional success is exact at every finite size, even though the expression above is a limit. Monotonicity in m follows by adding dummy data and ignoring the corresponding outcomes. This extends the result to success tending to one for m=o(√n) and zero for m/√n diverging.

## Why measuring the program early loses exactness

If training produces only a classical record, each nonzero training effect has a probability that is a nonnegative real analytic function of U, using a density relative to the trace measure for continuous outcomes. It is positive almost everywhere unless identically zero. For an exact conclusive string label the positive data effect conditioned on a given record must be supported on its one-dimensional ideal string ray for almost every U where that record occurs. To see this, integrate its nonnegative trace against the complement of the target ray over the basis and the record. Exactness makes the integral zero, so the integrand vanishes almost everywhere. Distinct generic rotations yield distinct rays, whose intersection is zero for m≥1. Every conclusive effect therefore vanishes almost surely. The joint quantum receiver escapes this restriction.

## Finite receiver in brief

Separate the total angular momentum J, act on its multiplicity space and allow each weight h to have a different probability of acceptance in that sector. The same weight can occur at several data spins j, so all the corresponding matrix inequalities must hold simultaneously. Sum accepted probabilities over J and thin by weight to the smallest total. This is implementable from the conclusive string and the measured J. It uses no knowledge of U. The analysis prices training copies and data batch size, with unrestricted coherent processing and no claim about gate complexity.

## Proof route

[A simultaneous Gram bound for every string](spin-sectors.md) gives the argument. [Prior work](../references/README.md) identifies the tools used. The [finite checks](../verification/README.md) probe the model and its boundary cases.
