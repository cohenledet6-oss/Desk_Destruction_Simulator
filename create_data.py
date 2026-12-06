# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 15:29:10 2026

@author: cohen
"""


"""
create_data.py
Creates desk design specifications and 1,000 loading scenarios.
"""

import os
import numpy as np
import pandas as pd

# Make sure the data folder exists
os.makedirs("data", exist_ok=True)

# --------------------------------------------------
# FOUR DESK DESIGNS
# --------------------------------------------------

desk_designs = [
    {
        "name": "Basic College",
        "material": "Plywood",
        "width": 0.45,
        "thickness": 0.018,
        "span": 1.00,
        "frame_material": "Metal",
        "maximum_deflection": 0.005
    },
    {
        "name": "Reinforced",
        "material": "Solid Wood",
        "width": 0.45,
        "thickness": 0.025,
        "span": 1.00,
        "frame_material": "Metal",
        "maximum_deflection": 0.005
    },
    {
        "name": "Heavy-Duty",
        "material": "Solid Wood",
        "width": 0.45,
        "thickness": 0.030,
        "span": 1.00,
        "frame_material": "Metal",
        "maximum_deflection": 0.003
    },
    {
        "name": "Budget",
        "material": "Particleboard",
        "width": 0.45,
        "thickness": 0.018,
        "span": 1.00,
        "frame_material": "Solid Wood",
        "maximum_deflection": 0.008
    }
]

design_df = pd.DataFrame(desk_designs)

design_df.to_csv("data/desk_designs.csv", index=False)

# --------------------------------------------------
# 1,000 LOADING SCENARIOS
# --------------------------------------------------

# Fixed random seed makes the simulation reproducible
rng = np.random.default_rng(222)

loads = rng.uniform(50, 1200, 1000)

load_cases = []

for i, load in enumerate(loads, start=1):

    if load < 300:
        category = "Light"

    elif load < 700:
        category = "Moderate"

    else:
        category = "Heavy"

    load_cases.append({
        "scenario_id": i,
        "load_N": round(float(load), 2),
        "category": category
    })

load_df = pd.DataFrame(load_cases)

load_df.to_csv("data/load_cases.csv", index=False)

# --------------------------------------------------
# CONFIRMATION
# --------------------------------------------------

print("DATA GENERATION COMPLETE")
print("------------------------")

print("\nDesk designs created:")
print(design_df[["name", "material", "frame_material"]])

print("\nLoading scenarios created:", len(load_df))

print("\nLoad range:")
print("Minimum:", round(load_df["load_N"].min(), 2), "N")
print("Maximum:", round(load_df["load_N"].max(), 2), "N")

print("\nFiles saved:")
print("data/desk_designs.csv")
print("data/load_cases.csv")
