# Exact batch readout from an antiparallel spin program

**How many later qubits can a finite quantum program measure in an unknown basis?**

A source supplies n labeled copies of each of two orthogonal qubit states. The receiver must later reproduce every outcome of a product measurement in that basis. Success is heralded and has to be exact, including on entangled input data.

**With n copies of each unknown qubit basis state and m later data qubits, optimal exact heralded product readout tends to exp(−c²) − √π c erfc(c) when m/(2√n) tends to positive c.**

At m near √n the limiting success probability is about 0.353855. Below this scale it tends to one, and above it tends to zero. The program consists of states in the unknown basis. No query to a measurement device or unitary is provided.

## Read and reproduce

- [Model and result](science/README.md) · [A simultaneous Gram bound for every string](science/spin-sectors.md)
- [Worked tutorial](learning/tutorial.md) · [30 milestones and source bridge](learning/README.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

From the repository root with Python 3.11 or later, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[Expected output and test boundaries](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
