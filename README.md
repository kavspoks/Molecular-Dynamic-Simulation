# Polymer Molecular Dynamics Analysis

This project contains Python scripts for analyzing polymer molecular dynamics (MD) simulation data using **MDAnalysis**.

The scripts compute structural and conformational properties such as:

* Average simulation box volume
* Radius of gyration (Rg)
* End-to-end distance (Ree)
* Per-chain and time-averaged conformations
* Histogram of end-to-end distance distribution

---

## Requirements

Install required packages:

```bash
pip install MDAnalysis numpy matplotlib
```

---

## Files

### `simulation_box_analysis.py`

Loads a LAMMPS data file and trajectory file to:

* Count total frames
* Compute average system volume across frames
* Display simulation box dimensions
* Extract molecular fragments

**Required input files:**

* `ultimate_test_data.data`
* `equilibration1_trajectory.lammpstrj`

---

### `polymer_conformation_analysis.py`

Performs polymer chain conformational analysis.

For each chain (excluding the first network molecule), it calculates:

* Radius of gyration (Rg)
* End-to-end distance (Ree)
* Time-averaged values
* Histogram of Ree distribution

**Required input files:**

* `{file_base}.data`
* `swelling_trajectory.lammpstrj`

Example:

```python
file_base = 'semiIPN_80seg_10conc_103chains_80mers'
```

**Output files generated:**

* `*_per_chain_per_frame_*_conformations.txt`
* `*_per_chain_averaged*_conformations.txt`

---

## How to Run

```bash
python February6.py
python February13.py
```

Make sure the data and trajectory files are in the same directory as the scripts.

---

## Notes

* Designed for LAMMPS trajectory files (`LAMMPSDUMP` format).
* The first molecular fragment is assumed to be the network polymer and is excluded from chain analysis.
* Ensure time step (`dt`) matches your simulation settings.

