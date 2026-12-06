# Desk Destruction Simulator
### ENGR 222 — Engineering Programming Project

**Student:** Cohen J. Ledet  
**Project:** Desk Destruction Simulator  
**Language:** Python

---

## 1. Introduction

The Desk Destruction Simulator is a Python-based engineering simulation designed to compare the structural performance of four different desk designs under varying applied loads.

The purpose of this project is to determine which desk design provides the best resistance to bending stress and excessive deflection.

The simulation evaluates 1,000 loading scenarios for each of four desk designs, resulting in 4,000 total engineering evaluations.

## 2. Project Overview

The four desk designs evaluated are:

1. Basic College
2. Reinforced
3. Heavy-Duty
4. Budget

The simulation considers four construction materials:

- Plywood
- Solid Wood
- Particleboard
- Metal support frame

The program calculates bending stress and vertical deflection for each applied load.

### Engineering requirements

A desk is considered to have failed if:

- Its bending stress exceeds the allowable stress of its tabletop material.
- Its vertical deflection exceeds its specified maximum deflection.

A desk must satisfy both requirements to be classified as safe.

### Engineering question

Which of the four desk designs provides the best structural performance under the simulated loading conditions?

## 3. Graphical Summary / Workflow

The program follows this workflow:

![Desk Destruction Simulator Workflow](figures/workflow.png)

1. Input: Read desk specifications and loading scenarios.
2. Validation: Check input data and create desk objects.
3. Engineering calculations: Calculate bending stress and deflection.
4. Analysis: Determine failures, calculate performance metrics, and rank designs.
5. Output: Generate CSV files, a text report, graphs, and an engineering recommendation.

## 4. Methods

### Engineering equations

**Bending stress:**

\[
\sigma=\frac{1.5PL}{bh^2}
\]

Where:

- P = Applied load (N)
- L = Desk span (m)
- b = Desk width (m)
- h = Desk thickness (m)

**Maximum deflection:**

\[
\delta=\frac{PL^3}{4Ebh^3}
\]

Where:

- P = Applied load (N)
- L = Desk span (m)
- E = Elastic modulus (Pa)
- b = Desk width (m)
- h = Desk thickness (m)

### Computational methods

The program uses NumPy to generate reproducible loading scenarios and perform numerical operations.

Pandas is used to read input data, organize simulation results, calculate statistics, and rank desk designs.

Matplotlib generates two engineering figures:

- Failure Rate Comparison
- Applied Load vs. Desk Deflection

### Python functions and modules

**main.py**
- load_input_data()
- create_desk_objects()
- run_simulations()
- analyze_results()
- create_figures()
- save_summary()
- main()

**engineering.py**
- validate_dimensions()
- calculate_stress()
- calculate_deflection()
- classify_failure()

**desk.py**
- DeskDesign class
- evaluate_load() method

The DeskDesign class stores the dimensions, materials, and engineering properties of each desk and evaluates its response to applied loads.

## 5. Repository Structure

```text
Desk_Destruction_Simulator/
│
├── README.md
├── main.py
├── create_data.py
│
├── desk_sim/
│   ├── __init__.py
│   ├── engineering.py
│   └── desk.py
│
├── data/
│   ├── desk_designs.csv
│   └── load_cases.csv
│
├── results/
│   ├── analyzed_results.csv
│   ├── design_summary.csv
│   ├── summary.txt
│   └── verification.txt
│
└── figures/
    ├── workflow.png
    ├── failure_rate_comparison.png
    └── load_vs_deflection.png
```

## 6. How to Run

### Requirements

Install the following Python libraries:

```bash
pip install numpy pandas matplotlib
```

### Execution instructions

1. Download or clone the GitHub repository.
2. Open the project folder in Spyder.
3. Set the working directory to the main project folder.
4. Run create_data.py to generate the input CSV files.
5. Run main.py to execute the simulation.
6. Open the results folder to view generated files.
7. Open the figures folder to view the engineering graphs.

The simulation uses a fixed random seed of 222 to make the generated loading scenarios reproducible.

## 7. Input Data and Validation

The program reads two CSV files:

**desk_designs.csv**

Contains the four desk designs, materials, widths, thicknesses, spans, and maximum allowable deflections.

**load_cases.csv**

Contains 1,000 simulated loading scenarios with their scenario identification numbers, applied loads, and load categories.

The program checks for:

- Missing required columns.
- Duplicate design names and scenario IDs.
- Invalid numerical values.
- Negative applied loads.
- Nonpositive desk dimensions and deflection limits.
- Invalid material selections.

Invalid input data produces an error instead of silently continuing with the simulation.

## 8. Results

The simulation completed 4,000 engineering evaluations.

### Design performance

| Design | Failure Rate | Safe Rate | Rank |
|---|---:|---:|---:|
| Heavy-Duty | 0% | 100% | 1 |
| Reinforced | 0% | 100% | 2 |
| Basic College | 68.6% | 31.4% | 3 |
| Budget | 83.2% | 16.8% | 4 |

### Figure 1: Failure Rate Comparison

![Failure Rate Comparison](figures/failure_rate_comparison.png)

This figure compares the percentage of failed loading scenarios for each desk design. The Heavy-Duty and Reinforced designs experienced no failures, while the Budget design had the highest failure rate.

### Figure 2: Applied Load vs. Desk Deflection

![Applied Load vs. Deflection](figures/load_vs_deflection.png)

This figure demonstrates how increasing applied loads affect the vertical deflection of each desk design.

## 9. Recommendation and Discussion

Based on the simulation results, the Heavy-Duty design is the recommended option.

It achieved a 100% safe rate across all 1,000 loading scenarios and had the lowest maximum deflection among the four designs.

The Reinforced design also achieved a 100% safe rate, making it another strong option.

The Basic College and Budget designs performed significantly worse, with failure rates of 68.6% and 83.2%, respectively.

The results demonstrate that desk dimensions and tabletop material properties can significantly influence structural performance.

## 10. Limitations and Future Improvements

This project uses a simplified analytical beam model. The tabletop is treated as a simply supported rectangular beam subjected to a centered point load.

The current simulation does not fully model:

- Metal frame reinforcement.
- Connections and joints.
- Buckling.
- Fatigue.
- Uneven load distribution.
- Dynamic impacts.

The frame material is recorded in the design data but is not included in the tabletop stress and deflection calculations.

Future improvements could include modeling the frame as part of the structural system, evaluating multiple load locations, and incorporating more realistic desk geometries.

## 11. Verification

One manual calculation was performed to verify the engineering equations.

For the Basic College desk under a 500 N applied load:

- Calculated bending stress: 5.144 MPa.
- Calculated deflection: 5.954 mm.
- Allowable stress: 20 MPa.
- Maximum permitted deflection: 5 mm.

The expected outcome is a deflection failure, which agrees with the simulation's engineering criteria.

---

**ENGR 222 — Desk Destruction Simulator**  
**Author: Cohen J. Ledet**
