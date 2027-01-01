# How many later qubits can a finite quantum program measure in an unknown basis?

Start with one copy of each basis vector and one data qubit. In a coordinate system aligned with the unknown direction these are an up spin, a down spin and one unknown data spin. The measurement itself cannot rely on knowing that direction. A total-spin measurement is allowed because rotating all three qubits leaves total spin invariant.

## Three spins

In the fully symmetric spin-3/2 sector there is just one multiplicity direction. Both data labels use it. Assigning that direction to either label could give a wrong answer. The receiver must reject it.

In the spin-1/2 sector the two labels occupy two directions with squared norms 2/3 and inner product of magnitude 1/3. The Gram eigenvalues are 1 and 1/3. Subtracting equal accepted mass 1/3 on each diagonal preserves positivity, and increasing it would make the smallest eigenvalue negative. Thus one datum can be measured exactly with probability 1/3. There is no estimate of the direction in this receiver.

## Many labels

Now a string with two zeros and two ones has magnetic number zero. It can contribute at total spin zero even though four data spins also admit spin two. Discarding every low-spin block would discard valid evidence. The simultaneous constraints keep each allowed weight, then compare all its data-spin copies.

At the square-root batch scale the receiver must balance these constraints over a growing number of strings. Near the center the coupled-spin matrix looks locally constant over several neighboring weights. A broad but microscopically central superposition independently limits how much of those strings can be accepted. The two calculations yield the same integral.

[Return to the map](README.md) · [Read the proof](../science/spin-sectors.md)
