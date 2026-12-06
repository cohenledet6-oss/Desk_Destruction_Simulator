# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 15:23:39 2026

@author: cohen
"""


"""
main.py
DESK DESTRUCTION SIMULATOR
ENGR 222 Engineering Project

Compares four desk designs under 1,000 loading scenarios.
Evaluates bending stress and vertical deflection.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from desk_sim.desk import DeskDesign


# --------------------------------------------------
# PROJECT FILE LOCATIONS
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
FIGURES_DIR = os.path.join(BASE_DIR, "figures")


# --------------------------------------------------
# FUNCTION 1: LOAD AND VALIDATE INPUT DATA
# --------------------------------------------------

def load_input_data():

    design_file = os.path.join(DATA_DIR, "desk_designs.csv")
    load_file = os.path.join(DATA_DIR, "load_cases.csv")

    designs = pd.read_csv(design_file)
    loads = pd.read_csv(load_file)

    required_design_columns = [
        "name", "material", "width", "thickness",
        "span", "frame_material", "maximum_deflection"
    ]

    required_load_columns = [
        "scenario_id", "load_N", "category"
    ]

    if not all(col in designs.columns for col in required_design_columns):
        raise ValueError("Desk design file is missing required columns.")

    if not all(col in loads.columns for col in required_load_columns):
        raise ValueError("Load case file is missing required columns.")

    if designs.empty or loads.empty:
        raise ValueError("Input files cannot be empty.")

    if designs["name"].duplicated().any():
        raise ValueError("Duplicate desk design names found.")

    if loads["scenario_id"].duplicated().any():
        raise ValueError("Duplicate scenario IDs found.")

    numeric_design_columns = [
        "width", "thickness", "span", "maximum_deflection"
    ]

    if not np.isfinite(
        designs[numeric_design_columns].to_numpy(dtype=float)
    ).all():
        raise ValueError("Desk dimensions contain invalid numbers.")

    if not np.isfinite(loads["load_N"].to_numpy(dtype=float)).all():
        raise ValueError("Loading data contains invalid numbers.")

    if (loads["load_N"] < 0).any():
        raise ValueError("Loads cannot be negative.")

    if (designs[numeric_design_columns] <= 0).any().any():
        raise ValueError("Desk dimensions and limits must be positive.")

    return designs, loads


# --------------------------------------------------
# FUNCTION 2: CREATE DESK OBJECTS
# --------------------------------------------------

def create_desk_objects(design_data):

    desk_objects = []

    for _, row in design_data.iterrows():

        desk = DeskDesign(
            name=row["name"],
            material=row["material"],
            width=float(row["width"]),
            thickness=float(row["thickness"]),
            span=float(row["span"]),
            frame_material=row["frame_material"],
            maximum_deflection=float(row["maximum_deflection"])
        )

        desk_objects.append(desk)

    return desk_objects


# --------------------------------------------------
# FUNCTION 3: RUN ALL ENGINEERING SIMULATIONS
# --------------------------------------------------

def run_simulations(desks, load_data):

    all_results = []

    for desk in desks:

        print(f"Testing: {desk.name}")

        for _, scenario in load_data.iterrows():

            result = desk.evaluate_load(
                float(scenario["load_N"])
            )

            result["scenario_id"] = int(scenario["scenario_id"])
            result["category"] = scenario["category"]

            all_results.append(result)

    results_df = pd.DataFrame(all_results)

    return results_df


# --------------------------------------------------
# FUNCTION 4: ANALYZE AND RANK DESIGNS
# --------------------------------------------------

def analyze_results(results):

    summary = (
        results.groupby(["design", "material"])
        .agg(
            total_tests=("scenario_id", "count"),
            failures=("failed", "sum"),
            average_stress_Pa=("stress_Pa", "mean"),
            maximum_stress_Pa=("stress_Pa", "max"),
            average_deflection_m=("deflection_m", "mean"),
            maximum_deflection_m=("deflection_m", "max")
        )
        .reset_index()
    )

    summary["failure_rate_percent"] = (
        summary["failures"] / summary["total_tests"] * 100
    )

    summary["safe_rate_percent"] = (
        100 - summary["failure_rate_percent"]
    )

    # Rank by lowest failure rate, then lowest maximum deflection
    summary = summary.sort_values(
        by=["failure_rate_percent", "maximum_deflection_m"],
        ascending=[True, True]
    ).reset_index(drop=True)

    summary["rank"] = np.arange(1, len(summary) + 1)

    return summary


# --------------------------------------------------
# FUNCTION 5: CREATE ENGINEERING FIGURES
# --------------------------------------------------

def create_figures(results, summary):

    os.makedirs(FIGURES_DIR, exist_ok=True)

    # FIGURE 1: FAILURE RATE COMPARISON

    plt.figure(figsize=(10, 6))

    plt.bar(
        summary["design"],
        summary["failure_rate_percent"],
        label="Failure rate"
    )

    plt.ylabel("Failure Rate (%)")
    plt.xlabel("Desk Design")
    plt.title("Failure Rate Comparison of Desk Designs")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        os.path.join(FIGURES_DIR, "failure_rate_comparison.png"),
        dpi=300
    )

    plt.close()

    # FIGURE 2: LOAD VS DEFLECTION

    plt.figure(figsize=(10, 6))

    for design in results["design"].unique():

        design_data = results[
            results["design"] == design
        ].sort_values("load_N")

        plt.scatter(
            design_data["load_N"],
            design_data["deflection_m"] * 1000,
            s=12,
            alpha=0.5,
            label=design
        )

    plt.xlabel("Applied Load (N)")
    plt.ylabel("Deflection (mm)")
    plt.title("Applied Load vs. Desk Deflection")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        os.path.join(FIGURES_DIR, "load_vs_deflection.png"),
        dpi=300
    )

    plt.close()


# --------------------------------------------------
# FUNCTION 6: SAVE ENGINEERING SUMMARY
# --------------------------------------------------

def save_summary(summary, results):

    os.makedirs(RESULTS_DIR, exist_ok=True)

    summary_file = os.path.join(RESULTS_DIR, "summary.txt")

    best = summary.iloc[0]

    with open(summary_file, "w", encoding="utf-8") as file:

        file.write("DESK DESTRUCTION SIMULATOR\n")
        file.write("==========================\n\n")

        file.write("ENGINEERING SIMULATION RESULTS\n\n")

        file.write(
            f"Number of desk designs: {summary['design'].nunique()}\n"
        )

        file.write(
            f"Number of loading scenarios: "
            f"{results['scenario_id'].nunique()}\n"
        )

        file.write(
            f"Total engineering evaluations: {len(results)}\n\n"
        )

        file.write("DESIGN RANKINGS\n")
        file.write("--------------------------\n")

        for _, row in summary.iterrows():

            file.write(
                f"\nRank {int(row['rank'])}: {row['design']}\n"
            )

            file.write(
                f"Material: {row['material']}\n"
            )

            file.write(
                f"Failure rate: {row['failure_rate_percent']:.2f}%\n"
            )

            file.write(
                f"Maximum stress: "
                f"{row['maximum_stress_Pa'] / 1e6:.2f} MPa\n"
            )

            file.write(
                f"Maximum deflection: "
                f"{row['maximum_deflection_m'] * 1000:.2f} mm\n"
            )

        file.write("\nENGINEERING RECOMMENDATION\n")
        file.write("--------------------------\n")

        file.write(
            f"Best-ranked design under the selected criteria: "
            f"{best['design']}\n"
        )

        file.write(
            f"Failure rate: {best['failure_rate_percent']:.2f}%\n"
        )

        file.write(
            "\nRanking is based on failure rate and maximum deflection. "
            "A lower failure rate is preferred.\n"
        )

        file.write(
            "\nLIMITATIONS\n"
            "The desktop is modeled as a simply supported rectangular "
            "beam under a centered point load. Frame reinforcement, "
            "joints, buckling, fatigue, and uneven load distribution "
            "are not modeled. Results are theoretical estimates.\n"
        )

    return summary_file


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

def main():

    os.makedirs(RESULTS_DIR, exist_ok=True)
    os.makedirs(FIGURES_DIR, exist_ok=True)

    try:

        print("\nDESK DESTRUCTION SIMULATOR")
        print("==========================\n")

        # Load data
        designs, loads = load_input_data()

        print("Input data loaded successfully.")
        print("Desk designs:", len(designs))
        print("Loading scenarios:", len(loads))

        # Create desk objects
        desks = create_desk_objects(designs)

        # Run engineering calculations
        results = run_simulations(desks, loads)

        # Verify expected simulation count
        expected_count = len(desks) * len(loads)

        if len(results) != expected_count:
            raise ValueError("Simulation count does not match expectation.")

        # Analyze and rank results
        summary = analyze_results(results)

        # Save CSV outputs
        results.to_csv(
            os.path.join(RESULTS_DIR, "analyzed_results.csv"),
            index=False
        )

        summary.to_csv(
            os.path.join(RESULTS_DIR, "design_summary.csv"),
            index=False
        )

        # Generate figures
        create_figures(results, summary)

        # Generate text report
        summary_file = save_summary(summary, results)

        # Display final results
        print("\nSIMULATION COMPLETE")
        print("===================")

        print("\nTotal engineering evaluations:", len(results))

        print("\nDESIGN RANKINGS:")
        print(
            summary[
                ["rank", "design", "failure_rate_percent",
                 "maximum_deflection_m"]
            ].to_string(index=False)
        )

        print("\nResults saved in:", RESULTS_DIR)
        print("Figures saved in:", FIGURES_DIR)
        print("Summary saved in:", summary_file)

    except FileNotFoundError as error:
        print("\nFILE ERROR:", error)
        print("Check that both CSV files exist inside the data folder.")

    except (ValueError, KeyError) as error:
        print("\nDATA OR ENGINEERING ERROR:", error)

    except Exception as error:
        print("\nUNEXPECTED ERROR:", error)
        raise


if __name__ == "__main__":
    main()
