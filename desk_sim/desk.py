# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 15:24:10 2026

@author: cohen
"""


"""
desk.py
Contains the DeskDesign class used in the simulation.
"""

from .engineering import (
    MATERIALS,
    validate_dimensions,
    calculate_stress,
    calculate_deflection,
    classify_failure
)


class DeskDesign:

    def __init__(self, name, material, width, thickness,
                 span, frame_material, maximum_deflection):

        if material not in MATERIALS:
            raise ValueError(f"Unknown material: {material}")

        if frame_material not in MATERIALS:
            raise ValueError(f"Unknown frame material: {frame_material}")

        validate_dimensions(width, thickness, span)

        if maximum_deflection <= 0:
            raise ValueError("Maximum deflection must be positive.")

        self.name = name
        self.material = material
        self.width = width
        self.thickness = thickness
        self.span = span
        self.frame_material = frame_material
        self.maximum_deflection = maximum_deflection

        self.elastic_modulus = MATERIALS[material]["elastic_modulus"]
        self.allowable_stress = MATERIALS[material]["allowable_stress"]

    def evaluate_load(self, load):

        if load < 0:
            raise ValueError("Load cannot be negative.")

        stress = calculate_stress(
            load, self.span, self.width, self.thickness
        )

        deflection = calculate_deflection(
            load, self.span, self.width,
            self.thickness, self.elastic_modulus
        )

        status = classify_failure(
            stress,
            deflection,
            self.allowable_stress,
            self.maximum_deflection
        )

        return {
            "design": self.name,
            "material": self.material,
            "load_N": load,
            "stress_Pa": stress,
            "deflection_m": deflection,
            "status": status,
            "failed": status != "Safe"
        }
