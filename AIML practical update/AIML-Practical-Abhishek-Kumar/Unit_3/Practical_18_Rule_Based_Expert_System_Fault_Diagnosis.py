"""Practical 18
Title / Sub Topic: Build a rule-based Expert System for Fault Diagnosis using IF-THEN production rules
Description (from supplied PDF): Write a Python program to build a rule-based Expert System for Fault Diagnosis (e.g., car trouble) using IF-THEN production rules.
"""

def diagnose(battery_ok, fuel_ok, engine_starts):
    if not battery_ok:
        return "Possible battery problem"
    if not fuel_ok:
        return "Fuel may be empty or unavailable"
    if battery_ok and fuel_ok and not engine_starts:
        return "Possible starter or ignition problem"
    return "No fault detected from the given checks"

print("Diagnosis:", diagnose(True, False, False))
# Sample Output:
# Diagnosis: Fuel may be empty or unavailable
