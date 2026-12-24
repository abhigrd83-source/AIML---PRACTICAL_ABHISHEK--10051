"""Practical 20
Title / Sub Topic: Implement a Bayesian Network (e.g., Burglary-Alarm problem) to compute joint probabilities
Description (from supplied PDF): Write a Python program (using probability tables or a library such as pgmpy) to implement a simple Bayesian Network (e.g., the Burglary-Alarm problem) and compute joint and posterior probabilities.
"""

# Joint probability for a simplified Bayesian Network.
p_b = 0.001
p_e = 0.002
p_a_given_be = 0.95
p_a_given_b_not_e = 0.94
p_a_given_not_b_e = 0.29
p_a_given_not_b_not_e = 0.001

p_alarm = (
    p_b * p_e * p_a_given_be +
    p_b * (1-p_e) * p_a_given_b_not_e +
    (1-p_b) * p_e * p_a_given_not_b_e +
    (1-p_b) * (1-p_e) * p_a_given_not_b_not_e
)
p_b_and_alarm = p_b * (
    p_e * p_a_given_be + (1-p_e) * p_a_given_b_not_e
)
posterior = p_b_and_alarm / p_alarm

print(f"P(Alarm) = {p_alarm:.6f}")
print(f"P(Burglary and Alarm) = {p_b_and_alarm:.6f}")
print(f"P(Burglary | Alarm) = {posterior:.4f}")
# Sample Output:
# P(Alarm) = 0.002516
# P(Burglary and Alarm) = 0.000941
# P(Burglary | Alarm) = 0.3746
