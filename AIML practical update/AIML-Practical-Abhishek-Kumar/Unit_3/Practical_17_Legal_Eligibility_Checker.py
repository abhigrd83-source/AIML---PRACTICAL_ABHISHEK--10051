"""Practical 17
Title / Sub Topic: Create a Legal Eligibility Checker using rule-based reasoning
Description (from supplied PDF): Write a Python program for a Legal Eligibility Checker that determines voting, driving, or employment eligibility using rule-based reasoning.
"""

def check_eligibility(age):
    result = {
        "Voting": age >= 18,
        "Driving (learner eligibility example)": age >= 18,
        "Employment (general age check)": age >= 18
    }
    return result

age = 19
print("Age:", age)
for activity, eligible in check_eligibility(age).items():
    print(f"{activity}: {'Eligible' if eligible else 'Not eligible'}")
# Sample Output:
# Age: 19
# Voting: Eligible
# Driving (learner eligibility example): Eligible
# Employment (general age check): Eligible
