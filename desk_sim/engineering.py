# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 15:24:08 2026

@author: cohen
"""


"""
engineering.py
Engineering calculations for the Desk Destruction Simulator.
All calculations use SI units.
"""

import numpy as np

# Material properties
MATERIALS = {
    "Plywood": {
        "elastic_modulus": 8.0e9,       # Pa
        "allowable_stress": 20.0e6      # Pa
    },
    "Solid Wood": {
        "elastic_modulus": 11.0e9,
        "allowable_stress": 30.0e6
    },
    "Particleboard": {
        "elastic_modulus": 3.0e9,
        "allowable_stress": 8.0e6
    },
    "Metal": {
        "elastic_modulus": 200.0e9,
        "allowable_stress": 150.0e6
    }
}


def validate_dimensions(width, thickness, span):
    """Check that desk dimensions are physically valid."""

    if width <= 0 or thickness <= 0 or span <= 0:
        raise ValueError("All desk dimensions must be positive.")

    if thickness >= width or thickness >= span:
        raise ValueError("Desk thickness must be smaller than width and span.")

    return True


def calculate_stress(load, span, width, thickness):
    """
    Calculate maximum bending stress for a simply
    supported rectangular beam with a center point load.

    load: Newtons
    span, width, thickness: meters
    Returns: Pascals
    """

    stress = (1.5 * load * span) / (width * thickness**2)

    return stress


def calculate_deflection(load, span, width, thickness, elastic_modulus):
    """
    Calculate maximum center deflection for a simply
    supported rectangular beam with a center point load.

    Returns: meters
    """

    deflection = (
        load * span**3
        / (4 * elastic_modulus * width * thickness**3)
    )

    return deflection


def classify_failure(stress, deflection, allowable_stress,
                     maximum_deflection):
    """Determine whether a desk passes engineering requirements."""

    stress_failed = stress > allowable_stress
    deflection_failed = deflection > maximum_deflection

    if stress_failed and deflection_failed:
        return "Stress and Deflection Failure"

    elif stress_failed:
        return "Stress Failure"

    elif deflection_failed:
        return "Deflection Failure"

    else:
        return "Safe"
